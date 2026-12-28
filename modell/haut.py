"""Haut: Kopf, Hände und Füße aus dem Hautmodell von Z-Anatomy, dazwischen eine geschlossene Füllung knapp unter den Muskeln, die Fugen schließt und Knochen abdeckt"""
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from skimage import measure
from anatomie import _baum, _strahl, einh
from kraeftig import glocke

SCHRITT = .003; ECKE = np.array([-.42, -.03, -.21]); FORM = (280, 610, 135)


def normalen(P, F):
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); o = np.zeros_like(P)
    for a in range(3): np.add.at(o, F[:, a], n)
    return einh(o)


def geschlossen(P):
    """1 = Haut wie im Modell (Kopf, Hände, Füße), 0 = Muskeln liegen frei"""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; hals = np.interp(z, [-.06, .0, .06], [1.500, 1.468, 1.455])
    return np.maximum.reduce([glocke((y - hals + .035) / .070) * np.maximum(glocke((.092 - x) / .02), y > 1.53), glocke((.885 - y) / .045) * (x > .195), glocke((.135 - y) / .05)])


def ruhe(P):
    """Hals: Sehnen nur andeuten"""
    return glocke((P[:, 1] - 1.39) / .04) * glocke((.125 - np.abs(P[:, 0])) / .03)


def hals(P):
    """Der Hals des Muskelmodells ist schmaler als der des Kopfs: auf dessen Breite bringen, sonst steht der Kopf wie auf einem Kragen"""
    x, y = np.abs(P[:, 0]), P[:, 1]; Q = P.copy(); w = glocke((y - 1.385) / .085) * glocke((.115 - x) / .055); Q[:, 0] *= 1 + .30 * w; Q[:, 2] = -.022 + (P[:, 2] + .022) * (1 + .10 * w); return Q


def handgelenk(P, mehr=.20):
    """Das Handgelenk der Vorlagen ist mit 14 cm Umfang zu dünn für die kräftigen Unterarme"""
    s = np.where(P[:, :1] < 0, -1, 1) * [1, 0, 0] + [0, 1, 1]; Q = P * s; a, h = np.array([.217, 1.118, -.040]), np.array([.268, .845, .035]); u = einh(h - a)
    w = Q - h; t = w @ u; q = w - np.outer(t, u); g = mehr * glocke((t + .135) / .10) * glocke((.055 - t) / .06) * (np.linalg.norm(q, axis=1) < .07) * (Q[:, 0] > .195); return (Q + q * g[:, None]) * s


def unterarm(P, grad=95):
    """Das Muskelmodell steht mit den Handflächen nach vorn, die Hände der Figur mit dem Daumen nach vorn. Der Unterarm dreht sich dafür vom Ellbogen bis zum Handgelenk mit, sonst trifft seine breite auf ihre schmale Seite"""
    a, h = np.array([.217, 1.118, -.040]), np.array([.268, .845, .035]); l = np.linalg.norm(h - a); u = (h - a) / l; s = np.where(P[:, :1] < 0, -1, 1) * [1, 0, 0] + [0, 1, 1]
    Q = P * s; w = Q - a; t = w @ u / l; laengs = np.outer(w @ u, u); q = w - laengs; am = (t > 0) & (np.linalg.norm(q, axis=1) < .085) & (Q[:, 0] > np.interp(Q[:, 1], [.70, 1.06, 1.25], [.198, .168, .158]))
    g = np.radians(grad) * np.clip((t - .06) / .88, 0, 1); g = g * am; d = q * np.cos(g)[:, None] + np.cross(u, q) * np.sin(g)[:, None]
    quer = einh(np.array([1., 0, 0]) - u[0] * u); d -= .0085 * glocke((t - .40) / .52)[:, None] * quer  # zur Mitte der Hand
    return handgelenk(np.where(am[:, None], a + laengs + d, Q) * s)


def schritt(P):
    """Schritt: bleibt glatt wie bei einer Puppe"""
    x, y = np.abs(P[:, 0]), P[:, 1]; return np.maximum(glocke((.075 - x) / .03) * glocke((.895 - y) / .03) * glocke((y - .755) / .03), glocke((.045 - x) / .03) * glocke((.975 - y) / .04) * glocke((y - .84) / .03) * (P[:, 2] < -.03))  # vorn, dahinter das Steißbein


def raster(P, F):
    """Dreiecke dicht abtasten und in ein Würfelgitter eintragen"""
    V = np.zeros(FORM, bool); T = P[F]; n = np.ceil(np.maximum(np.linalg.norm(T[:, 1] - T[:, 0], axis=1), np.linalg.norm(T[:, 2] - T[:, 0], axis=1)) / (SCHRITT * .8)).astype(int).clip(1, 40)
    for k in np.unique(n):
        t = T[n == k]; a, b = np.meshgrid(np.arange(k + 1) / k, np.arange(k + 1) / k); w = a + b <= 1.0001
        for u, v in zip(a[w], b[w]): i = np.round((t[:, 0] + (t[:, 1] - t[:, 0]) * u + (t[:, 2] - t[:, 0]) * v - ECKE) / SCHRITT).astype(int); i = i[((i >= 0) & (i < FORM)).all(1)]; V[tuple(i.T)] = True
    return V


def teil(P):
    """0 Rumpf, 1 Arm, 2 Bein, mit Überlappung an Schulter und Hüfte: gibt je Teil an, ob der Punkt dazugehört"""
    x, y = np.abs(P[:, 0]), P[:, 1]; innen = np.interp(y, [.70, 1.06, 1.25, 1.33], [.198, .168, .150, .120]); arm = (x > innen) & (y < 1.46) & (y > .70); return [(~arm | (x < innen + .012)) & (y > .84), arm, ~arm & (y < .95)]


def abstand(V):
    """Abstand zur Oberfläche eines Körpers im Gitter: innen positiv, in Metern"""
    return (ndimage.distance_transform_edt(V) - ndimage.distance_transform_edt(~V)).astype('f4') * SCHRITT


def ausfuellen(V):
    for a in ((1, 0, 2), (0, 1, 2), (2, 0, 1)): V = np.stack([ndimage.binary_fill_holes(q) for q in V.transpose(a)]).transpose(np.argsort(a))
    return V


def ziehhaut(muskeln, knochen, koerper, dicke=.0012, furche=.0035):
    """Eine durchgehende Haut, über Muskeln und Knochen gezogen und mit Kopf, Händen und Füßen (koerper: Liste von Netzen) verschmolzen.
    furche: wie tief sie höchstens zwischen zwei Muskeln einsinkt. Rechnet auf dem unveränderten Modell, kräftig gemacht wird danach"""
    tm, tk = teil(muskeln[0][muskeln[1]].mean(1)), teil(knochen[0][knochen[1]].mean(1)); D = np.full(FORM, -.05, 'f4'); X = ECKE[0] + SCHRITT * np.arange(FORM[0])[:, None]; Y = ECKE[1] + SCHRITT * np.arange(FORM[1])[None]
    # Arm und Rumpf, Bein und Bein bleiben unterhalb von Achsel und Schritt getrennt
    innen = np.interp(Y, [.70, 1.06, 1.25, 1.33], [.198, .168, .158, .150]); frei = np.minimum(np.where(Y < 1.27, np.abs(np.abs(X) - innen) - .002, 1), np.where(Y < .81, np.abs(X) - .002, 1))[:, :, None].astype('f4')

    def eins(a):
        i, s = a; seite = lambda P, F, w: F[w & ((P[F].mean(1)[:, 0] * s > 0) if s else True)]; V = raster(muskeln[0], seite(*muskeln, tm[i])) | raster(knochen[0], seite(*knochen, tk[i])); r = tuple(slice(max(q.min() - 8, 0), q.max() + 9) for q in np.nonzero(V)); V = V[r]
        zu_ = lambda w: ndimage.distance_transform_edt(ndimage.distance_transform_edt(~V) * SCHRITT < w) * SCHRITT > w
        eng, weit = abstand(ausfuellen(zu_(.004))), abstand(ausfuellen(zu_(.012))); return r, np.maximum(eng, weit - furche) + dicke

    with ThreadPoolExecutor(5) as e: teile = list(e.map(eins, ((0, 0), (1, 1), (1, -1), (2, 1), (2, -1))))
    for r, d in teile: D[r] = np.maximum(D[r], d)
    D = np.minimum(D, frei)
    for P, F in koerper:
        V = raster(P, F); r = tuple(slice(max(q.min() - 8, 0), q.max() + 9) for q in np.nonzero(V)); V = V[r]; V = ausfuellen(ndimage.distance_transform_edt(~V) < 1.6); d = abstand(V) - 1.6 * SCHRITT; a, w = D[r], .010; h = np.clip(.5 + .5 * (a - d) / w, 0, 1); D[r] = a * h + d * (1 - h) + w * h * (1 - h) * .5
    v, f, _, _ = measure.marching_cubes(ndimage.gaussian_filter(D, .8), 0); v = v * SCHRITT + ECKE; f = f[:, ::-1]
    n = connected_components(coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), (len(v),) * 2))[1]; g = np.bincount(n[f[:, 0]]); f = f[g[n[f[:, 0]]] == g.max()]; print('Stücke', np.sort(g)[::-1][:6])
    u, k = np.unique(f, return_inverse=True); v, f = v[u], k.reshape(-1, 3)
    for _ in range(25): v = glaetten(v, f)  # die Stufen des Gitters verschwinden, die Form kommt danach genau aus den Muskeln
    return v, f


def verfeinern(P, F):
    e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, k = np.unique(e, axis=0, return_inverse=True); a, b, c = k.reshape(3, -1) + len(P); return np.concatenate([P, P[u].mean(1)]), np.concatenate([np.stack(q, 1) for q in ((F[:, 0], a, c), (a, F[:, 1], b), (c, b, F[:, 2]), (a, b, c))])


def mitteln(F, n):
    """Nachbarmittel als Matrix"""
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); M = coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (n, n)).tocsr(); return diags(1 / np.maximum(np.asarray(M.sum(1)).ravel(), 1)) @ M


def durchschauen(P, N, muskeln, VN, vor=.012, weite=.035):
    """Welcher Muskel liegt unter jedem Hautpunkt: Höhe über der Haut, Dreieck (-1 = keiner), Normale des Muskels"""
    Q, F = muskeln; T = Q[F]; i = np.arange(len(F)); t, w = _strahl(P + N * vor, -N, Q, F, np.ones(len(F), bool), *_baum(T.min(1), T.max(1), T.mean(1), i), i, weite); ok = w >= 0; H = P + N * (vor - np.where(ok, t, vor))[:, None]; f = F[np.maximum(w, 0)]
    a, b, c = Q[f[:, 0]], Q[f[:, 1]], Q[f[:, 2]]; k = np.cross(b - a, c - a); d = (k * k).sum(1) + 1e-20; g1 = np.einsum('ij,ij->i', np.cross(H - a, c - a), k) / d; g2 = np.einsum('ij,ij->i', np.cross(b - a, H - a), k) / d
    n = einh(VN[f[:, 0]] * (1 - g1 - g2)[:, None] + VN[f[:, 1]] * g1[:, None] + VN[f[:, 2]] * g2[:, None]); n *= np.where(np.einsum('ij,ij->i', n, N) < 0, -1, 1)[:, None]; return np.where(ok, vor - t, np.nan), w, np.where(ok[:, None], n, N)


def anschmiegen(P, F, zu, Q, QN):
    """Im Übergang die gezogene Haut genau auf das feine Netz von Kopf, Hand und Fuß legen (Q, QN), dann dort abschneiden: keine sichtbare Naht. Sie reicht ein gutes Stück unter die Hand, sonst klafft beim Vereinfachen ein Loch"""
    w = zu > .02; d, k = cKDTree(Q).query(P[w], 5, workers=-1); g = 1 / (d + .001); g /= g.sum(1, keepdims=True); n = einh((QN[k] * g[..., None]).sum(1)); q = (Q[k] * g[..., None]).sum(1); z = np.einsum('ij,ij->i', q - P[w], n).clip(-.025, .025)
    P = P.copy(); P[w] += n * (z * glocke(zu[w] * 2))[:, None]; return P, F[zu[F].min(1) < .9995]


def glaetten(P, F):
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); g = np.maximum(np.bincount(e.ravel(), minlength=len(P)), 1)
    for f in (.5, -.52): s = np.stack([np.bincount(e[:, 0], P[e[:, 1], d], len(P)) + np.bincount(e[:, 1], P[e[:, 0], d], len(P)) for d in range(3)], 1) / g[:, None]; P = np.where((g > 1)[:, None], P + f * (s - P), P)
    return P


def raender(P, zu, tief=.17):
    """Den Rand der Haut an Hals, Hand- und Fußgelenk zur Achse hin einziehen, damit er unter den Muskeln verschwindet statt wie eine Manschette abzustehen"""
    Q = P.copy(); y = P[:, 1]
    for w in (y > 1.3, *(((np.abs(P[:, 0]) > .195) & (y > .5) & (y < 1.) & (P[:, 0] * s > 0)) for s in (1, -1)), *(((y < .3) & (P[:, 0] * s > 0)) for s in (1, -1))):
        q = np.flatnonzero(w & (zu < 1))
        if len(q): m = [np.mean([P[q, d].min(), P[q, d].max()]) for d in (0, 2)]; Q[q[:, None], [0, 2]] += (np.array(m) - P[q][:, [0, 2]]) * (tief * 2.2 * (1 - zu[q]) ** 1.5)[:, None]
    return Q
