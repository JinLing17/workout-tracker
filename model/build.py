"""Creates model/figure-model.js. Call: python model/build.py, then node model/images.mjs
One continuous skin, pulled over the muscles of the anatomy model (skin.py) and made stronger (muscular.py). Head, fists and bone weights come from the MakeHuman body (human.py).
Fine details (fibers, furrows, muscle borders) are transferred from the dense mesh into images, plus a simplified mesh. The app only gets finished images of it"""
import human as mensch
import base64, hashlib, io, json, sys, tempfile, time
from pathlib import Path
import numba as nb
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
sys.path.insert(0, str(Path(__file__).parent))
import anatomy as anatomie, skin as haut
from anatomy import M, MUSKELN, einh
from meshes import sichtbar, verringern
from shape import gestalt, weichheit
from muscular import glocke
from read_makehuman import KNOCHEN
from fist import richtung

RUNDEN = 60  # Thickness of the skin layer
BILD, FEIN, DUNKEL = 2048, .42, .22  # Edge length of the images, how strongly fibers and furrows show through the skin
KOPF = 1.06  # Size of the head relative to the source
start = time.time(); sag = lambda *a: print(f'{time.time() - start:5.1f}s', *a, flush=True)
D = np.load(Path(__file__).parent / 'z-anatomy' / 'figure.npz'); mp, mf, mi = haut.unterarm(haut.hals(D['mp'].astype(float))), D['mf'], D['mi']; spiegel = np.array([-1, 1, 1])
ME = np.concatenate([mp, mp * spiegel]); MF = np.concatenate([mf, mf[:, ::-1] + len(mp)]); MI = np.concatenate([mi, mi]); w = haut.geschlossen(ME[MF].mean(1)) < .9; MF_, MI_ = MF[w], MI[w]
tausch = np.array([KNOCHEN.index(k[:-1] + {'L': 'R', 'R': 'L'}[k[-1]]) if k[-1] in 'LR' else i for i, k in enumerate(KNOCHEN)])


def kopf_(p): return np.stack([p[..., 0] * KOPF, 1.4936 + (p[..., 1] - .72) * KOPF, -.023 + (p[..., 2] - .03) * KOPF], -1)


def rahmen(d, s): d = einh(d); s = einh(s - d * (s @ d)); return np.stack([d, s, np.cross(d, s)], 1)


def fussgewicht(p):
    """Foot on the foot bone, the toes from the ball on at the toe bone: when standing on tiptoe they bend instead of sinking into the floor"""
    z = glocke((p[:, 2] - .070) / .035); w = np.zeros((len(p), len(KNOCHEN))); i = np.arange(len(p)); links = p[:, 0] > 0
    w[i, np.where(links, KNOCHEN.index('fussL'), KNOCHEN.index('fussR'))] = 1 - z; w[i, np.where(links, KNOCHEN.index('zehenL'), KNOCHEN.index('zehenR'))] = z; return w


def bauchmuskeln(code, Q):
    """The straight abdominal muscle lies under the tendon sheet of the oblique one: within its width it counts"""
    g = ME[MF_[np.isin(MI_, [i for i, k in enumerate(anatomie.KUERZEL) if k == 'ao'])]].mean(1); y = np.linspace(.86, 1.25, 27); b = [np.abs(g[np.abs(g[:, 1] - q) < .02, 0]).max(initial=0) for q in y]
    drin = (code == MUSKELN.index('obl')) & (Q[:, 2] > 0) & (Q[:, 1] < 1.26) & (Q[:, 0] < np.interp(Q[:, 1], y, b) - .002); sag('Bauchmuskel bis', np.round(b[::6], 3)); return np.where(drin, np.where(Q[:, 1] < 1.0, MUSKELN.index('au'), MUSKELN.index('ao')), code)


# ---------- Dense skin: shape, weights and drawing, cached ----------
def dicht():
    import human as h
    kn, W = h.kn, h.W; na = haut.normalen(h.v, h.tri); teile = []; gel = {}; ton_ = np.full(len(h.v), .95)
    # Head: subdivide the coarser points twice so that hairline and eyebrows become sharp
    u, k = np.unique(h.tri[h.v[h.tri][:, :, 1].min(1) > .62], return_inverse=True); kp, kf, kn_, kw, ka = h.v[u], k.reshape(-1, 3), na[u], W[u], h.ist_auge[u].astype(float); ok = np.abs(kp[kf][:, :, 0]).max(1) < .13; kf = kf[ok]
    teile.append(('kopf', kopf_(kp), kf, kn_, kw, np.concatenate([kp, ka[:, None]], 1)))
    # Fists: rigidly from the wrist of one body to the wrist of the other, thumb forward
    for s, m in (('L', 1), ('R', -1)):
        g = lambda k, e=0: kn[f'{k}.{s}'][e]
        spk = np.array([m, 1, 1]); f0, f1 = g('finger3-1') - g('wrist') if h.OFFEN else richtung(kn, s), (M['hand'] - M['ellbogen']) * spk; q0 = g('finger5-1') - g('finger2-1'); R = rahmen(f1, np.array([0, 0, -1.])) @ rahmen(f0, q0).T; ziel = M['hand'] * spk
        a = KNOCHEN.index('hand' + s); b = KNOCHEN.index('ua2' + s); w = (W[:, a] + W[:, b] > .6) & ((h.v - g('wrist')) @ einh(f0) > -.05); F = h.tri[w[h.tri].all(1)]; u, k = np.unique(F, return_inverse=True); p = haut.handgelenk((h.v[u] - g('wrist')) @ R.T + ziel)
        teile.append(('hand' + s, p, k.reshape(-1, 3), na[u] @ R.T, W[u], None)); gel['quer' + s] = R @ q0
    u, k = np.unique(D['ff'], return_inverse=True); p, F = D['fp'][u].astype(float), k.reshape(-1, 3); fw = fussgewicht(p); teile.append(('fuss', p, F, haut.normalen(p, F), fw, None))
    koerper = [(haut.raender(p, haut.geschlossen(p), .10), F[haut.geschlossen(p)[F].min(1) > .02]) for _, p, F, *_ in teile]
    v, f = haut.ziehhaut((ME, MF), (haut.unterarm(haut.hals(D['kp'].astype(float))), D['kf']), koerper); sag('Haut gezogen', len(f))
    zk = [haut.geschlossen(p) > .02 for _, p, *_ in teile]; QP, QN = (np.concatenate([t[i][z] for t, z in zip(teile, zk)]) for i in (1, 3)); v, f = haut.anschmiegen(v, f, haut.geschlossen(v), QP, QN)
    u, k = np.unique(f, return_inverse=True); v, f = v[u], k.reshape(-1, 3)
    # Shape: place exactly on the muscles, bridge narrow gaps, calm the neck, smooth crotch
    EN = haut.normalen(ME, MF_); z0 = haut.geschlossen(v); N = haut.normalen(v, f); G = haut.mitteln(f, len(v))
    for _ in range(4): N = einh(N + G @ N)
    t, _, _ = haut.durchschauen(v, N, (ME, MF_), EN); ok = np.isfinite(t) & (np.abs(t) < .011); g = ok * 1.; t = np.where(ok, t, 0)
    for _ in range(30): q = G @ g; t = np.where(ok | (q == 0), t, (G @ (g * t)) / np.maximum(q, 1e-9)); g = np.where(ok, 1, np.minimum(q, .9))
    gl = t.copy()
    for _ in range(10): gl = G @ gl
    t = np.maximum(t, gl - .0022); rz = haut.ruhe(v) * .85; gw = gl.copy()
    for _ in range(25): gw = G @ gw
    t = t * (1 - rz) + np.maximum(t, gw) * rz
    for _ in range(2): t = .5 * t + .5 * (G @ t)
    v = v + N * ((t + .0008) * (1 - z0))[:, None]; rz = (haut.ruhe(v) * (1 - z0))[:, None]
    for _ in range(12): v = v + rz * .6 * (G @ v - v)
    rz = (glocke(z0 * (1 - z0) * 5))[:, None]
    for _ in range(25): v = v + rz * .6 * (G @ v - v)
    v = haut.anschmiegen(v, f, haut.geschlossen(v), QP, QN)[0]
    sch = haut.schritt(v)[:, None]
    for _ in range(350): v = v + .7 * sch * (G @ v - v)
    # Weights: from the corresponding place of the MakeHuman body, then smoothed across the skin
    li = (h.v[:, 0] > -.001) & (h.gilt > .3); flagge = lambda x, y, a: a * .12 * glocke((1.36 - y) / .05); QO = np.concatenate([h.ORT[li, :3], teile[0][1], teile[1][1], teile[3][1]]); QW = np.concatenate([W[li], *(teile[i][4] for i in (0, 1, 3))]); QA = np.concatenate([h.ORT[li, 6], np.zeros(len(teile[0][1])), np.ones(len(teile[1][1])), np.zeros(len(teile[3][1]))])
    o = QO[:, 0] > -.001; baum = cKDTree(np.concatenate([QO, flagge(*QO.T[:2], QA)[:, None]], 1)[o]); QW = QW[o]; a = np.abs(v[:, 0]); arm = glocke((a - np.interp(v[:, 1], [.70, 1.06, 1.25, 1.33], [.198, .168, .158, .150])) / .006 + .5)
    d, k = baum.query(np.concatenate([a[:, None], v[:, 1:], flagge(a, v[:, 1], arm)[:, None]], 1), 12, workers=-1); g = 1 / (d + .004) ** 2; g /= g.sum(1, keepdims=True); VW = (QW[k] * g[..., None]).sum(1); VW[v[:, 0] < 0] = VW[v[:, 0] < 0][:, tausch]
    fs = glocke((.125 - v[:, 1]) / .05)[:, None]; fw = fussgewicht(v); VW = VW * (1 - fs) + fw * fs
    # Armpit: on the torso the arm only pulls along at the top, on the arm the torso likewise. Otherwise raising the arm stretches out a flying membrane
    rs = np.where(v[:, 0] > 0, KNOCHEN.index('brust'), KNOCHEN.index('brust')); ob = np.isin(np.arange(len(KNOCHEN)), [i for i, k in enumerate(KNOCHEN) if k[:2] in ('oa', 'ua') or k[:4] == 'hand']); o1 = np.where(v[:, 0] > 0, KNOCHEN.index('oa1L'), KNOCHEN.index('oa1R')); y = v[:, 1]; i = np.arange(len(v))
    s = VW[:, ob].sum(1); lass = np.minimum(s, .45 * glocke((y - 1.19) / .11)); nur = (arm < .5) & (y < 1.30) & (y > .70); g = np.where(nur, lass / np.maximum(s, 1e-9), 1); VW[:, ob] *= g[:, None]; VW[i, rs] += np.where(nur, s - lass, 0)
    s = VW[:, ~ob].sum(1); lass = np.minimum(s, .45 * glocke((y - 1.21) / .09)); nur = (arm >= .5) & (y < 1.30) & (y > .70); g = np.where(nur, lass / np.maximum(s, 1e-9), 1); VW[:, ~ob] *= g[:, None]; VW[i, o1] += np.where(nur, s - lass, 0)
    for _ in range(25): VW = .4 * VW + .6 * (G @ VW)
    ba, be = KNOCHEN.index('bauch'), KNOCHEN.index('becken'); ab = VW[:, ba] * (1 - glocke((v[:, 1] - .86) / .16)); VW[:, ba] -= ab; VW[:, be] += ab  # Buttocks and crotch belong to the pelvis, otherwise the skin tears when bending forward
    mi_ = .65 * (glocke((.075 - np.abs(v[:, 0])) / .05) * glocke((.92 - v[:, 1]) / .07) * glocke((v[:, 1] - .72) / .04))[:, None]; paar = np.zeros(len(KNOCHEN)); paar[[KNOCHEN.index('os1L'), KNOCHEN.index('os1R')]] = .5; VW = VW * (1 - mi_) + paar * mi_  # The middle between the legs moves with both
    for _ in range(12): VW = .4 * VW + .6 * (G @ VW)
    # The foot only pulls at the ankle, not up into the calf. Otherwise the lower leg buckles when the shin leans over the flat foot
    def knoechel(p, w):
        fz = [i for i, k in enumerate(KNOCHEN) if k[:4] in ('fuss', 'zehe')]; s = w[:, fz].sum(1); lass = np.minimum(s, glocke((.140 - p[:, 1]) / .075)); unten = p[:, 1] < .5; w = w.copy()
        g = np.where(unten, lass / np.maximum(s, 1e-9), 1); w[:, fz] *= g[:, None]; w[np.arange(len(p)), np.where(p[:, 0] > 0, KNOCHEN.index('us2L'), KNOCHEN.index('us2R'))] += np.where(unten, s - lass, 0); return w
    VW = knoechel(v, VW); teile = [(name, p, F, n, knoechel(p, w), roh) for name, p, F, n, w, roh in teile]
    # At the seam head, fist and foot move exactly like the skin below
    baum = cKDTree(v); teile2 = []
    for name, p, F, n, w, roh in teile: d, k = baum.query(p, 4, workers=-1); g = glocke((.022 - d[:, 0]) / .016)[:, None]; teile2.append((name, p, F, n, w * (1 - g) + VW[k].mean(1) * g, roh))
    teile = teile2; v = v - haut.normalen(v, f) * (.0010 * glocke((haut.geschlossen(v) - .80) / .1))[:, None]
    sag('Form und Gewichte'); grob = [(v, f, VW)]
    # Zeichnung am doppelt feinen Netz: Richtung, Furche, Muskel
    p, F = haut.verfeinern(v, f); z0 = haut.geschlossen(p); G = haut.mitteln(F, len(p)); N = haut.normalen(p, F); Ng = N.copy()
    for _ in range(3): Ng = einh(Ng + G @ Ng)
    t, w, nm = haut.durchschauen(p, Ng, (ME, MF_), EN); tiefe = np.where(np.isfinite(t) & (t > -.007), t, 0); gm = tiefe.copy()
    for _ in range(14): gm = G @ gm
    sch = haut.schritt(p); a = np.abs(p[:, 0]); achsel = glocke((a - .125) / .02) * glocke((.215 - a) / .02) * glocke((p[:, 1] - 1.12) / .05) * glocke((1.34 - p[:, 1]) / .03) * glocke((np.abs(N[:, 0]) - .45) / .3); wz = (1 - .75 * achsel) * (1 - z0) * (1 - .8 * haut.ruhe(p)) * (1 - sch); furche = np.clip((gm - tiefe - .0004) / .0032, 0, 1); furche = (.5 * furche + .5 * (G @ furche)) * wz; m = np.where((w >= 0) & (t > np.where(sch > .1, -.02, -.006)), MI_[np.maximum(w, 0)], -2)
    Q = p * [1, 1, 1]; Q[:, 0] = np.abs(Q[:, 0]); code = np.where(m == -2, 99, anatomie.farbe(np.where(m < 0, -1, m), Q)[0]); code = bauchmuskeln(code, Q); nz = einh(N * (1 - FEIN * wz)[:, None] + nm * (FEIN * wz)[:, None]) - N; sag('Zeichnung', len(p))
    # Every point gets the muscle that prevails around it: smooth borders instead of fringes
    da = np.flatnonzero(code != 99); d, k = cKDTree(p[da]).query(p, 90, workers=-1); g = np.exp(-(d / .0075) ** 2) + 1e-9; best = np.zeros(len(p)); neu = np.full(len(p), 63)
    for c in np.unique(code[da]): s = (g * (code[da][k] == c)).sum(1); w = s > best; best[w] = s[w]; neu[w] = c
    grob_ = da[::7]; q = np.flatnonzero(achsel > .3); d2, k = cKDTree(p[grob_]).query(p[q], 140, workers=-1); g = np.exp(-(d2 / .016) ** 2) + 1e-9; best = np.zeros(len(q))
    for c in np.unique(code[grob_]): s = (g * (code[grob_][k] == c)).sum(1); w = s > best; best[w] = s[w]; neu[q[w]] = c
    neu[(d[:, 0] > .02) | (z0 > .5)] = 63; neu[(a < .03) & (p[:, 2] < -.05) & (p[:, 1] > .845) & (p[:, 1] < .890 + 1.4 * a)] = MUSKELN.index('gm'); hoch = [(p, F, nz, furche, neu, np.full(len(p), .95))]; sag('Muskelgrenzen')
    for name, p, F, n, w, roh in teile:
        z = haut.geschlossen(p); F = F[z[F].min(1) > .90]; grob.append((p, F, w)); X = np.concatenate([p, n, roh if roh is not None else np.zeros((len(p), 4))], 1)
        for _ in range(2 if name == 'kopf' else 1): X, F = haut.verfeinern(X, F)
        ton = np.full(len(X), .95)
        if name == 'kopf':
            x, y, zt = np.abs(X[:, 6]), X[:, 7], X[:, 8]; H, B = h.HAAR, h.BRAUE; k = np.clip((y - np.interp(zt, *H) + .10 * np.clip(x - .035, 0, 1) * np.clip((zt - .05) / .05, 0, 1)) / np.interp(zt, [.03, .10], [.045, .012]) + .5, 0, 1) * (y > .78); ton = ton * (1 - k) + .17 * k
            ton *= 1 - .65 * np.exp(-(((x - B[0]) / .017) ** 4 + ((y - B[1] + 9 * (x - B[0]) ** 2) / .0036) ** 2)) * (zt > .08); a = h.v[h.ist_auge & (h.v[:, 0] > 0)].mean(0); r = np.hypot(x - a[0], y - a[1]); ton = np.where(X[:, 9] > .99, np.where(r < .0026, .06, np.where(r < .0062, .32, .95)), ton)
        n = einh(X[:, 3:6]); hoch.append((X[:, :3], F, n - haut.normalen(X[:, :3], F), np.zeros(len(X)), np.full(len(X), 63), ton))
    kn_y = lambda y: .905 + (y - kn['upperleg01.L'][0][1]) * 1.042
    gel |= dict(becken=[0, .905, -.015], bauch=[0, kn_y(kn['spine04'][0][1]), -.030], brust=[0, kn_y(kn['spine03'][1][1]), -.040], hals=kopf_(kn['neck01'][0]), kopf=kopf_(kn['head'][0]), scheitel=kopf_(kn['head'][1]))
    for s, m in (('L', 1), ('R', -1)): gel |= {k + s: np.array(q) * [m, 1, 1] for k, q in dict(schulter=(.022, 1.405, -.005), oa=M['schulter'], ua=M['ellbogen'], hand=M['hand'], os=M['huefte'], us=M['knie'], fuss=M['fuss'], zehen=(.085, .02, .085)).items()}
    return grob, hoch, gel


schluessel = hashlib.md5(b''.join((Path(__file__).parent / n).read_bytes() for n in ('skin.py', 'human.py', 'read_makehuman.py', 'anatomy.py', 'meshes.py', 'fist.py')) + (str(mensch.OFFEN) + Path(__file__).read_text('utf-8').split('# ---------- Verein')[0]).encode()).hexdigest()[:10]; ablage = Path(tempfile.gettempdir()) / f'figur-dicht-{schluessel}.npy'
if ablage.exists(): grob, hoch, gel = np.load(ablage, allow_pickle=True)
else: grob, hoch, gel = dicht(); o = np.empty(3, object); o[:] = [grob, hoch, gel]; np.save(ablage, o, allow_pickle=True)
sag('dichte Haut fertig')

# ---------- Simplifying ----------
def weich(p, F, runden):
    """Skin layer: smooth muscle strands mainly on chest and belly, transitions to head, hand and foot stay"""
    g = (weichheit(p) * (1 - np.clip(haut.geschlossen(p) * 4, 0, 1)))[:, None]; G = haut.mitteln(F, len(p))
    for _ in range(runden): p = p + .6 * g * (G @ p - p); p = p - .55 * g * (G @ p - p)
    return p


grob[0] = (weich(grob[0][0], grob[0][1], RUNDEN), *grob[0][1:]); p, F, nz, *r = hoch[0]; g = weichheit(p); hoch[0] = (weich(p, F, RUNDEN * 4), F, nz * (1 - .75 * g)[:, None], *r); sag('Hautschicht')


def buff(p, F): q = gestalt(p); return q, haut.normalen(q, F)


P, N, W, FF, o = [], [], [], [], 0
for (p, F, w), ziel in zip(grob, (68000, 15000, 5000, 5000, 7000)):
    q, n = buff(p, F)
    if len(F) < 100000: F = F[sichtbar(q, F, (q[:0], F[:0]), n=60)[0][F].max(1) >= 2]  # Leave out the oral cavity and other hidden faces
    F = verringern(q, n, F, ziel)
    u, k = np.unique(F, return_inverse=True); P.append(q[u]); N.append(n[u]); W.append(w[u]); FF.append(k.reshape(-1, 3) + o); o += len(u)
teil = np.repeat(np.arange(len(P)), [len(p) for p in P]); P, N, W, F = (np.concatenate(q) for q in (P, N, W, FF)); sag('Dreiecke', len(F), 'Punkte', len(P))
ao = sichtbar(P, F, (P[:0], F[:0]), n=80, tief=.05)[1]; HP, HN, HX = [], [], []
ao = np.where(P[:, 1] < .16, np.maximum(ao, .8), ao)  # Heel: skin and foot lie on top of each other and would shade each other
for p, f, nz, fu, co, ton in hoch: u = np.unique(f); q, n = buff(p, f); HP.append(q[u]); HN.append(einh(n + nz)[u]); HX.append(np.stack([fu, co, ton], 1)[u])
ht = np.repeat(np.arange(len(HP)), [len(p) for p in HP]); HP, HN, HX = (np.concatenate(q) for q in (HP, HN, HX))
# Seam: the same lighting on both sides in the transition to head, fist and foot
k = cKDTree(P).query(P, 24, workers=-1)[1]; naht = (teil[k] != teil[:, None]).any(1); ao = np.where(naht, np.maximum(ao, np.sort(ao[k], 1)[:, 16]), ao)

# ---------- Unwrapping: faces by viewing direction per body part, pieces packed tightly into the image ----------
gruppe = np.array([1 if k.startswith(('oa', 'ua', 'hand')) else 2 if k.startswith(('os', 'us', 'fuss', 'zehen')) else 0 for k in KNOCHEN]) * 2 + np.array([k[-1] == 'R' for k in KNOCHEN]); gf = gruppe[W[F].sum(1).argmax(1)]; nf = einh(np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])); A = np.concatenate([np.eye(3), -np.eye(3)]); wert = nf @ A.T - [0, .25, 0, 0, .25, 0]
ed = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); nr = np.tile(np.arange(len(F)), 3); o = np.lexsort(ed.T); g = (ed[o][1:] == ed[o][:-1]).all(1); na, nb_ = nr[o][:-1][g], nr[o][1:][g]
for _ in range(6): s = np.zeros_like(wert); np.add.at(s, na, wert[nb_]); np.add.at(s, nb_, wert[na]); wert = .5 * wert + s * .1667
wert -= 9 * (nf @ A.T < .08); ri = wert.argmax(1)


def stuecke(): e = (ri[na] == ri[nb_]) & (gf[na] == gf[nb_]); return connected_components(coo_matrix((np.ones(e.sum()), (na[e], nb_[e])), (len(F),) * 2))[1]


fein = np.where(teil[F[:, 0]] > 1, 12, 80)  # Hands and feet have narrow folds: large pieces would overlap in the image there and get dark spikes
for runde in range(24):  # Give splinters to the largest neighbor
    st = stuecke(); gr = np.bincount(st); klein = gr[st] < fein
    for a, b in ((na, nb_), (nb_, na)): w = klein[a] & (gr[st[b]] > gr[st[a]]) & (gf[a] == gf[b]) & ((nf[a] * A[ri[b]]).sum(1) > np.where(teil[F[:, 0]][a] > 1, .03, .03 if runde < 12 else -.35)); ri[a[w]] = ri[b[w]]
quer = {0: (2, 1), 1: (0, 2), 2: (0, 1), 3: (2, 1), 4: (0, 2), 5: (0, 1)}; ax = np.array([quer[r] for r in ri])


def legen(m):
    """Shelves: tall pieces first. m = pixels per meter"""
    g = np.ceil((hi - lo) * m).astype(int) + 8; platz = np.zeros((ns, 2)); x = y = h = 0
    for i in np.argsort(-g[:, 1]):
        if x + g[i, 0] > BILD: x, y, h = 0, y + h, 0
        if g[i, 0] > BILD or y + g[i, 1] > BILD: return None
        platz[i] = x + 4, y + 4; x += g[i, 0]; h = max(h, g[i, 1])
    return platz


@nb.njit(cache=True)
def fuellen(UV, nr, baryz):
    B = nr.shape[0]
    for f in range(len(UV)):
        a, b, c = UV[f]; d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(d) < 1e-9: continue
        for y in range(max(0, int(min(a[1], b[1], c[1])) - 1), min(B - 1, int(max(a[1], b[1], c[1])) + 1) + 1):
            for x in range(max(0, int(min(a[0], b[0], c[0])) - 1), min(B - 1, int(max(a[0], b[0], c[0])) + 1) + 1):
                u = ((x - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (y - a[1])) / d; w = ((b[0] - a[0]) * (y - a[1]) - (x - a[0]) * (b[1] - a[1])) / d
                if u >= -.01 and w >= -.01 and u + w <= 1.01: nr[y, x] = f; baryz[y, x, 0] = 1 - u - w; baryz[y, x, 1] = u; baryz[y, x, 2] = w


# Where skin overlaps within the same piece (thumb in front of the fingers), the hidden place including its margin gets a piece of its own
for runde in range(8):
    st = stuecke(); ns = st.max() + 1; UV = np.take_along_axis(P[F], np.repeat(ax[:, None], 3, 1), 2); lo = np.full((ns, 2), 9.); hi = np.full((ns, 2), -9.)
    for a in range(3): np.minimum.at(lo, st, UV[:, a]); np.maximum.at(hi, st, UV[:, a])
    m = 2000
    while (platz := legen(m)) is None: m *= .985
    UV = (UV - lo[st][:, None]) * m + platz[st][:, None]; nr = np.full((BILD, BILD), -1); by = np.zeros((BILD, BILD, 3)); fuellen(UV, nr, by)
    x, y = np.rint(UV.mean(1)).astype(int).T; o = nr[y, x]; ort = (P[F[o]] * by[y, x][..., None]).sum(1); weg = (o >= 0) & (teil[F[:, 0]] > 1) & (np.linalg.norm(ort - P[F].mean(1), axis=1) > .003); e1, e2 = UV[:, 1] - UV[:, 0], UV[:, 2] - UV[:, 0]; soll = np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]) / 2
    falte = (soll > 4) & (np.bincount(nr[nr >= 0], minlength=len(F)) < .4 * soll) & ~weg; sag('Stücke', ns, 'Bildpunkte je Meter', int(m), 'verdeckt', weg.sum(), 'in Falten', falte.sum())
    if not (weg | falte).any() or runde == 7: break
    for _ in range(3): q = weg.copy(); e = (st[na] == st[nb_]); np.logical_or.at(q, na[e], weg[nb_[e]]); np.logical_or.at(q, nb_[e], weg[na[e]]); weg = q
    gf = gf + (weg | falte) * 100 * (runde + 1)
da = nr >= 0; f = F[nr[da]]; g = by[da][..., None]; tp = (P[f] * g).sum(1); tn = einh((N[f] * g).sum(1)); ta = (ao[f] * g[..., 0]).sum(1); tt = teil[f[:, 0]]
d, k = cKDTree(HP).query(tp, 8, workers=-1); g = 1 / (d + .0004) ** 2 * np.clip((HN[k] * tn[:, None]).sum(2) - .1, 1e-4, 1) * np.where(ht[k] == tt[:, None], 1, .02); g /= g.sum(1, keepdims=True); bn = einh((HN[k] * g[..., None]).sum(1)); bx = (HX[k] * g[..., None]).sum(1); code = HX[np.take_along_axis(k, g.argmax(1)[:, None], 1)[:, 0], 1]
nah = tuple(ndimage.distance_transform_edt(~da, return_distances=False, return_indices=True)); sag('Bilder gefüllt', round(da.mean(), 2))


def bild(w, art, **kw): z = np.zeros((BILD, BILD, w.shape[1]), np.uint8); z[da] = np.round(np.clip(w, 0, 1) * 255); z = z[nah]; b = io.BytesIO(); Image.fromarray(z if z.shape[2] == 3 else z[..., 0]).save(b, art, **kw); return b.getvalue()


b_n = bild(bn * .5 + .5, 'JPEG', quality=86, subsampling=0); b_f = bild(np.stack([1 - DUNKEL * bx[:, 0], ta, bx[:, 2]], 1), 'JPEG', quality=84, subsampling=0); b_m = bild((code / 255)[:, None], 'WEBP', lossless=True, method=4)

# ---------- Duplicate points at the cut edges and store them ----------
eck = np.concatenate([F.reshape(-1, 1), np.repeat(st, 3)[:, None]], 1); _, i, k = np.unique(eck, axis=0, return_index=True, return_inverse=True); u = F.reshape(-1)[i]; I = k.reshape(-1, 3); I = I[np.argsort(I.min(1), kind='stable')]; assert len(u) < 65536, len(u)
bi = np.argsort(-W[u], 1, kind='stable')[:, :4]; bw = np.take_along_axis(W[u], bi, 1); bw /= bw.sum(1, keepdims=True); skala = float(np.abs(P).max()); b64 = lambda a: base64.b64encode(a if isinstance(a, bytes) else a.tobytes()).decode()
g = {k: (np.array(q) if k.startswith('quer') else gestalt(np.array([q], float))[0]) for k, q in gel.items()}; rumpf = P[(np.abs(P[:, 0]) < .12) & (P[:, 1] > .85) & (P[:, 1] < 1.40)]
aus = dict(n=len(u), skala=skala, knochen=KNOCHEN, muskeln=MUSKELN, gelenke={k: [round(float(x), 4) for x in q] for k, q in g.items()}, ruecken=round(float(g['becken'][2] - rumpf[:, 2].min()), 3), pos=b64(np.round(P[u] / skala * 32767).astype('<i2')), nor=b64(np.round(N[u] * 127).astype(np.int8)), bi=b64(bi.astype(np.uint8)), bw=b64(np.round(bw * 255).astype(np.uint8)), uv=b64(np.round((UV.reshape(-1, 2)[i] + .5) / BILD * 65535).astype('<u2')), drei=b64(I.astype('<u2')), richtung=b64(b_n), flaeche=b64(b_f), muskel=b64(b_m))
ziel_ = Path(__file__).parent / f"figure-model{'-open' if mensch.OFFEN else ''}.js"
ziel_.write_text('/* Created by model/build.py, do not edit by hand. Head, fists and bone weights: MakeHuman (CC0). Body: BodyParts3D - The Database Center for Life Science - CC-BY-SA 2.1 Japan; Z-Anatomy - The open source atlas of anatomy - CC-BY-SA 4.0. This file is licensed under CC-BY-SA 4.0. */\nwindow.KOERPER=' + json.dumps(aus, separators=(',', ':')) + ';\n', encoding='utf-8')
sag(ziel_.stat().st_size // 1024, 'KB, Bilder', [len(b) // 1024 for b in (b_n, b_f, b_m)], 'Punkte', len(u), 'Dreiecke', len(I), 'Rücken', aus['ruecken'], 'ohne Fläche:', [q for j, q in enumerate(MUSKELN) if not (code == j).any()])
