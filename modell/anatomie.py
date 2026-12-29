"""Transfers the real muscles (Z-Anatomy) to our body: for every skin point find the matching place on the anatomy model and look from outside to inside there"""
from pathlib import Path
import numba as nb
import numpy as np

A = np.load(Path(__file__).parent / 'z-anatomy' / 'muskeln.npz'); KUERZEL = [str(k) for k in A['kuerzel']]; NAMEN = [str(k) for k in A['namen']]
einh = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
# Joints on the anatomy model (left side, meters)
M = dict(schulter=(.178, 1.378, -.030), ellbogen=(.217, 1.118, -.040), hand=(.268, .845, .035), huefte=(.092, .905, -.015), knie=(.084, .455, -.018), fuss=(.074, .075, -.052)); M = {k: np.array(v) for k, v in M.items()}
# Torso: our height -> height on the anatomy model
HOEHE = np.array([(-.10, .66), (.04, .785), (.08, .845), (.129, .905), (.24, 1.03), (.32, 1.10), (.435, 1.205), (.583, 1.365), (.625, 1.42), (.70, 1.475), (.78, 1.545)]).T
MUSKELN = 'bo bm bu dv ds dh rota to tm tu lat uruecken bl bk bra tl ts td brr fb fs ao au obl hueftb rf vl vm adduktoren gm gd bf se ga so ti sa tmj sar'.split()
ARM = {'bl', 'bk', 'bra', 'tl', 'ts', 'td', 'brr', 'fb', 'fs'}


_Z = np.random.default_rng(7).random((256, 256))


def rauschen(u, v):
    """Smooth random pattern, 0 to 1"""
    a, b = np.floor(u).astype(int), np.floor(v).astype(int); f, g = u - a, v - b; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); z = lambda i, j: _Z[(a + i) & 255, (b + j) & 255]
    return (z(0, 0) * (1 - f) + z(1, 0) * f) * (1 - g) + (z(0, 1) * (1 - f) + z(1, 1) * f) * g


@nb.njit(cache=True)
def _baum(lo, hi, mi, idx, blatt=6):
    n = len(idx); KL = np.zeros((2 * n, 3)); KH = np.zeros((2 * n, 3)); K = np.zeros((2 * n, 2), np.int64); st = [(0, 0, n)]; frei = 1
    while st:
        k, a, b = st.pop()
        for d in range(3):
            l, h = 1e9, -1e9
            for i in range(a, b): l = min(l, lo[idx[i], d]); h = max(h, hi[idx[i], d])
            KL[k, d], KH[k, d] = l, h
        if b - a <= blatt: K[k, 0], K[k, 1] = -a - 1, b; continue
        d = np.argmax(KH[k] - KL[k]); s = idx[a:b].copy(); o = np.argsort(mi[s, d]); idx[a:b] = s[o]; m = (a + b) // 2
        K[k, 0], K[k, 1] = frei, frei + 1; st.append((frei, a, m)); st.append((frei + 1, m, b)); frei += 2
    return KL[:frei], KH[:frei], K[:frei]


@nb.njit(parallel=True, cache=True)
def _strahl(O, D, P, F, erlaubt, KL, KH, K, idx, weite):
    n = len(O); T = np.full(n, np.inf); W = np.full(n, -1, np.int64)
    for i in nb.prange(n):
        o, d = O[i], D[i]; best = weite; st = np.zeros(64, np.int64); z = 1
        while z:
            z -= 1; k = st[z]; t0, t1 = 0., best
            for a in range(3):
                v = d[a] if abs(d[a]) > 1e-9 else 1e-9; x, y = (KL[k, a] - o[a]) / v, (KH[k, a] - o[a]) / v
                if x > y: x, y = y, x
                t0 = max(t0, x); t1 = min(t1, y)
            if t0 > t1: continue
            if K[k, 0] >= 0: st[z] = K[k, 0]; st[z + 1] = K[k, 1]; z += 2; continue
            for j in range(-K[k, 0] - 1, K[k, 1]):
                f = idx[j]
                if not erlaubt[f]: continue
                a, b, c = P[F[f, 0]], P[F[f, 1]], P[F[f, 2]]
                e0, e1, e2 = b[0] - a[0], b[1] - a[1], b[2] - a[2]; g0, g1, g2 = c[0] - a[0], c[1] - a[1], c[2] - a[2]
                h0, h1, h2 = d[1] * g2 - d[2] * g1, d[2] * g0 - d[0] * g2, d[0] * g1 - d[1] * g0; det = e0 * h0 + e1 * h1 + e2 * h2
                if abs(det) < 1e-14: continue
                s0, s1, s2 = o[0] - a[0], o[1] - a[1], o[2] - a[2]; u = (s0 * h0 + s1 * h1 + s2 * h2) / det
                if u < 0 or u > 1: continue
                q0, q1, q2 = s1 * e2 - s2 * e1, s2 * e0 - s0 * e2, s0 * e1 - s1 * e0; v = (d[0] * q0 + d[1] * q1 + d[2] * q2) / det
                if v < 0 or u + v > 1: continue
                t = (g0 * q0 + g1 * q1 + g2 * q2) / det
                if 0 < t < best: best = t; W[i] = f; T[i] = t
    return T, W


class Atlas:
    def __init__(s):
        s.P = A['P'].astype(float); F = A['F'].astype(np.int64); I = A['I'].astype(int); mi = s.P[F].mean(1)
        # The tendon sheet of the oblique abdominal muscle covers the straight one: leave it out above it. The same for that of the latissimus above the back extensors
        ist = lambda k: np.isin(I, [i for i, n in enumerate(KUERZEL) if n == k]); g = mi[ist('ao')]; y = np.linspace(.86, 1.25, 27)
        rand = np.array([np.percentile(g[np.abs(g[:, 1] - h) < .012, 0], 97) for h in y]); s.rand = (y, np.convolve(np.pad(rand, 2, 'edge'), np.ones(5) / 5, 'valid'))
        s.F, s.I = F, I; T = s.P[s.F]; lo, hi = T.min(1), T.max(1); s.idx = np.arange(len(s.F)); s.baum = _baum(lo, hi, T.mean(1), s.idx)
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); s.N = einh(n); vn = np.zeros_like(s.P)
        for a in range(3): np.add.at(vn, s.F[:, a], n)
        s.VN = einh(vn); arm = np.array([k in ARM or NAMEN[i].startswith('Coraco') for i, k in enumerate(KUERZEL)]); rumpf = np.array([k in ('ao', 'obl', 'sa', 'uruecken', 'gm', 'gd', 'to', 'tm', 'tu', 'hueftb') for k in KUERZEL])
        s.fuer_rumpf, s.fuer_arm = ~arm[s.I], ~rumpf[s.I]; s.ohne_schraeg = s.fuer_rumpf & np.array([k != 'obl' for k in KUERZEL])[s.I]
        # Tendons: where a muscle is much thinner in cross section than at its belly
        s.sehne = np.zeros(len(s.P)); s.achse = np.zeros((len(KUERZEL), 3)); s.quer = np.zeros((len(KUERZEL), 2, 3))
        for i, k in enumerate(KUERZEL):
            p = np.unique(s.F[s.I == i])
            if not len(p): continue
            q = s.P[p]; c = q.mean(0); _, _, V = np.linalg.svd(q - c, full_matrices=False); s.achse[i] = V[0]; s.quer[i] = V[1:]
            if k == '=': s.sehne[p] = 1; continue
            t = (q - c) @ V[0]; b = np.linspace(t.min(), t.max(), 31); r = np.array([np.sqrt(((q[w] - q[w].mean(0)) @ V[1:].T).var(0).prod() ** .5) if (w := (t >= b[j]) & (t <= b[j + 1])).sum() > 3 else 0 for j in range(30)])
            r = np.convolve(np.pad(r, 2, 'edge'), np.ones(5) / 5, 'valid'); s.sehne[p] = np.clip(1.35 - np.interp(t, (b[1:] + b[:-1]) / 2, r) / r.max() / .42, 0, 1)

    def schauen(s, Q, D, arm, weite=.16, vor=.07):
        """Q: points on the anatomy model, D: direction outward. Returns muscle (-1 = none), distance from skin to muscle, normal, hit point, tendon"""
        n = len(Q); t = np.full(n, np.inf); w = np.full(n, -1, np.int64)
        for wo, erl in ((arm, s.fuer_arm), (~arm, s.fuer_rumpf)): t[wo], w[wo] = _strahl(Q[wo] + D[wo] * vor, -D[wo], s.P, s.F, erl, *s.baum, s.idx, weite)
        r = ~arm; t2, w2 = _strahl(Q[r] + D[r] * vor, -D[r], s.P, s.F, s.ohne_schraeg, *s.baum, s.idx, weite); H = Q[r] + D[r] * (vor - np.where(np.isfinite(t2), t2, vor))[:, None]
        mitte = (H[:, 2] > 0) & (H[:, 1] < 1.255) & (H[:, 1] > .84) & (H[:, 0] < np.interp(H[:, 1], *s.rand) - .002) & (w2 >= 0) & np.isin(s.I[np.maximum(w2, 0)], [i for i, k in enumerate(KUERZEL) if k == 'ao']); t[r] = np.where(mitte, t2, t[r]); w[r] = np.where(mitte, w2, w[r])
        ok = w >= 0; T = np.where(ok, t, vor); H = Q + D * (vor - T)[:, None]; f = s.F[np.maximum(w, 0)]; a, b, c = s.P[f[:, 0]], s.P[f[:, 1]], s.P[f[:, 2]]
        N = s.N[np.maximum(w, 0)]; d = np.abs(np.einsum('ij,ij->i', np.cross(b - a, c - a), N)) + 1e-15; g1 = np.abs(np.einsum('ij,ij->i', np.cross(H - a, c - a), N)) / d; g2 = np.abs(np.einsum('ij,ij->i', np.cross(b - a, H - a), N)) / d; g = np.stack([1 - g1 - g2, g1, g2], 1)
        n_ = einh((s.VN[f] * g[..., None]).sum(1)); n_ *= np.sign(np.einsum('ij,ij->i', n_, D))[:, None]
        return np.where(ok, s.I[np.maximum(w, 0)], -1), T - vor, n_, H, (s.sehne[f] * g).sum(1)


def abbilden(P, N, arm, unterarm, bein, G):
    """Moves skin points (right side mirrored) with normals to the anatomy model, limb by limb, blended by bone weight in between"""
    def rahmen(a, b, vorn): d = einh(b - a); f = einh(vorn - d * (vorn @ d)); return d, f, np.cross(f, d)
    def glied(a, b, vorn, a2, b2, vorn2, breit, dreh=None):
        d, f, q = rahmen(a, b, vorn); d2, f2, q2 = rahmen(a2, b2, vorn2); L, L2 = np.linalg.norm(b - a), np.linalg.norm(b2 - a2); r = P - a; t = r @ d / L; x, y = r @ f * breit, r @ q * breit; nx, ny, nt = N @ f, N @ q, N @ d
        if dreh is not None: w = np.radians(dreh(t)); c, s = np.cos(w), np.sin(w); x, y, nx, ny = c * x - s * y, s * x + c * y, c * nx - s * ny, s * nx + c * ny
        return a2 + np.outer(t * L2, d2) + np.outer(x, f2) + np.outer(y, q2), np.outer(nx, f2) + np.outer(ny, q2) + np.outer(nt, d2)
    s, e, h = G('upperarm01'), G('lowerarm01'), G('wrist'); hu, kn, fu = G('upperleg01'), G('lowerleg01'), G('foot'); z = np.array([0, 0, 1.])
    # Forearm: like the upper arm at the elbow, rotated along towards the hand. On the anatomy model the palm faces forward, the thumb outward
    d, f, q = rahmen(e, h, s - e); hand = G('finger3-1') - h; innen = np.cross(G('finger5-1') - G('finger2-1'), hand); innen = innen if innen[1] < 0 else -innen; wK = np.degrees(np.arctan2(innen @ q, innen @ f))
    d2, f2, q2 = rahmen(M['ellbogen'], M['hand'], M['schulter'] - M['ellbogen']); wM = np.degrees(np.arctan2(z @ q2, z @ f2)); dw = (wM - wK + 180) % 360 - 180
    O = glied(s, e, h - e, M['schulter'], M['ellbogen'], M['hand'] - M['ellbogen'], .72); U = glied(e, h, s - e, M['ellbogen'], M['hand'], M['schulter'] - M['ellbogen'], .72, lambda t: dw * np.clip(t, 0, 1))
    S = glied(hu, kn, z, M['huefte'], M['knie'], z, .82); W = glied(kn, fu, z, M['knie'], M['fuss'], z, .78)
    y = P[:, 1]; yk, sx, zk, zm, sz = PROFIL; X = np.interp(y, yk, sx); R = (np.stack([P[:, 0] * X, np.interp(y, *HOEHE), (P[:, 2] - np.interp(y, yk, zk)) * np.interp(y, yk, sz) + np.interp(y, yk, zm)], 1), N / np.stack([X, np.ones_like(X), np.interp(y, yk, sz)], 1))
    glocke = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1)); tk = (P - kn) @ einh(fu - kn) / np.linalg.norm(fu - kn); wade = glocke(tk / .16 + .5); aus = []
    for i in (0, 1):
        B = S[i] * (1 - wade[:, None]) + W[i] * wade[:, None]; o = O[i] * (1 - unterarm[:, None]) + U[i] * unterarm[:, None]
        aus.append(R[i] * (1 - arm - bein)[:, None] + o * arm[:, None] + B * bein[:, None])
    return aus[0], einh(aus[1])


PROFIL = None


def profil(v, arm):
    """Width and depth of both torsos per height"""
    global PROFIL
    P = A['P']; I = A['I']; w = np.isin(np.arange(len(P)), np.unique(A['F'][np.isin(I, [i for i, k in enumerate(KUERZEL) if k in ('ao', 'obl', 'lat', 'gm', 'gd', 'bm', 'bo', 'bu', 'to', 'tm', 'tu', 'sa', 'uruecken')])])); Q = P[w]; yk = np.linspace(-.02, .72, 20); o = []
    for h in yk:
        k = v[(np.abs(v[:, 1] - h) < .025) & (arm < .3) & (np.abs(v[:, 0]) < .26)]; m = Q[np.abs(Q[:, 1] - np.interp(h, *HOEHE)) < .02]; o.append((np.percentile(m[:, 0], 99.5) / k[:, 0].max(), (k[:, 2].max() + k[:, 2].min()) / 2, (m[:, 2].max() + m[:, 2].min()) / 2, np.ptp(m[:, 2]) / np.ptp(k[:, 2])))
    o = np.array(o).T; o[0] = np.where(yk > .48, np.interp(yk, [.48, .583, .72], [min(.85, o[0][np.searchsorted(yk, .48)]), .178 / .224, .8]), np.clip(o[0], .6, 1.1)); o[3] = np.clip(o[3], .6, 1.2); o = np.array([np.convolve(np.pad(q, 1, 'edge'), [.25, .5, .25], 'valid') for q in o]); PROFIL = (yk, *o)


def farbe(m, H):
    """Muscle number for the coloring and extra tendon. The lower back lies under the tendon sheet of the latissimus"""
    nr = np.array([MUSKELN.index(k) if k in MUSKELN else 63 for k in KUERZEL] + [63])[m]; x, y = H[:, 0], H[:, 1]; ist = lambda k: nr == MUSKELN.index(k)
    platte = np.clip((np.interp(y, [.93, 1.03, 1.20], [.125, .100, .0]) - x) / .012, 0, 1) * (ist('lat') | ist('uruecken'))
    nr = np.where(ist('ao') & (y < 1.0), MUSKELN.index('au'), nr); return np.where((platte > .5) & (x < .062), MUSKELN.index('uruecken'), np.where((platte > .5) & ist('lat'), 63, nr)), platte


def faser(m, H):
    """Fine stripes along the main direction of every muscle, 0 to 1"""
    a = np.einsum('ij,ij->i', H, AT.achse[m]); b, c = (np.einsum('ij,ij->i', H, AT.quer[m][:, k]) for k in (0, 1)); return .6 * rauschen(b * 420 + c * 260 + m * 17, a * 22) + .4 * rauschen(b * 900 + c * 500 + m * 5, a * 40)


AT = Atlas()
