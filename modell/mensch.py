"""Menschlicher Körper (MakeHuman, CC0): liefert Kopf, geschlossene Fäuste, Knochengewichte und die Zuordnung jeder Hautstelle zum Anatomiemodell"""
import os
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from lesen import GESICHT, KNOCHEN, laden, ziel
from gestalt import FRAU
import anatomie
from anatomie import AT, MUSKELN, einh, rauschen

v, quads, kn, gew, vt, uvq, KOERPER = laden()
n = len(v); quads = np.array(quads)
HAAR = ([-.12, -.03, .02, .06, .11, .16], [.765, .775, .822, .850, .884, .893]) if FRAU else ([-.12, -.03, .02, .06, .11, .16], [.785, .797, .835, .848, .882, .890])  # Haaransatz: Höhe je Tiefe (hinten -> vorn)
BRAUE = (.030, .839)
einh = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)


def drehung(achse, w):
    x, y, z = einh(np.array(achse, float)); c, s = np.cos(w), np.sin(w); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + s * K + (1 - c) * K @ K


W = np.zeros((n, len(KNOCHEN)))
for b, l in gew.items():
    for i, w in l:
        if i < n: W[i, KNOCHEN.index(ziel(b))] += w

# ---------- Gesicht der Frau: die männlichen Züge der Vorlage zurücknehmen, Lage und Größe des Kopfs bleiben ----------
def gesicht(v, staerke=.50):
    w = sum(W[:, i] for i, k in enumerate(KNOCHEN) if k == 'kopf'); k = w > .9; d = GESICHT['mann']; B = v - d; b0, v0 = B[k].mean(0), v[k].mean(0); s = ((B[k] - b0) * (v[k] - v0)).sum() / ((B[k] - b0) ** 2).sum()
    rest = v - (v0 + s * (B - b0)); q = v - staerke * (np.clip((w - .3) / .6, 0, 1) ** 2 * np.clip((v[:, 1] - .722) / .045, 0, 1))[:, None] * rest
    # Kiefer schmaler, zum Kinn hin zulaufend; Lippen etwas voller
    x, y, z = v.T; k = np.exp(-((y - .765) / .030) ** 2) * np.clip((z - .02) / .06, 0, 1) * np.clip((y - .722) / .02, 0, 1); q[:, 0] *= 1 - .07 * k; return q


GES = gesicht(v) if FRAU else None
# ---------- Hand: Fingerglieder beugen. Faust zum Greifen, HAND=offen für flache Hände (Liegestütz, Dehnen) ----------
OFFEN = os.environ.get('HAND') == 'offen'
for s in 'LR':
    quer = kn[f'finger5-1.{s}'][0] - kn[f'finger2-1.{s}'][0]
    for f in range(1, 6):
        A, neu = [], np.zeros_like(v); summe = np.zeros(n); R, t = np.eye(3), np.zeros(3)
        for g, grad in zip((1, 2, 3), ((2, 4, 3) if OFFEN else (12, 25, 30) if f == 1 else (62, 78, 50))):
            kopf, ende, _ = kn[f'finger{f}-{g}.{s}']
            if f == 1:
                achse = np.cross(ende - kopf, kn[f'finger3-1.{s}'][1] - kopf)
            else:
                achse = quer if s == 'L' else -quer
            c = R @ kopf + t; R2 = drehung(R @ einh(achse), np.radians(grad)) @ R
            R, t = R2, c - R2 @ kopf
            for i, w in gew.get(f'finger{f}-{g}.{s}', []):
                if i < n: neu[i] += w * (v[i] @ R.T + t); summe[i] += w
        v += neu - summe[:, None] * v

# ---------- Gewichte ----------
def vier(W):
    i = np.argsort(-W, axis=1, kind='stable')[:, :4]; w = np.take_along_axis(W, i, 1); return i, w / w.sum(1, keepdims=True)


bi, bw = vier(W)
haupt = np.array([KNOCHEN[i] for i in bi[:, 0]])

# ---------- Nachbarn, Normalen, Plastizität ----------
tri = np.concatenate([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]])
E = np.concatenate([quads[:, [a, (a + 1) % 4]] for a in range(4)]); E = np.concatenate([E, E[:, ::-1]])
grad = np.bincount(E[:, 0], minlength=n)


def glatt(x, k):
    for _ in range(k):
        s = np.stack([np.bincount(E[:, 0], x[E[:, 1], d], n) for d in range(x.shape[1])], 1) / grad[:, None]
        x = .5 * x + .5 * s
    return x


def normalen(p):
    f = np.cross(p[tri[:, 1]] - p[tri[:, 0]], p[tri[:, 2]] - p[tri[:, 0]])
    return einh(np.stack([sum(np.bincount(tri[:, k], f[:, d], n) for k in range(3)) for d in range(3)], 1))


N0 = normalen(v)
G = lambda name: kn[name + '.L'][0]
anteil = lambda W, teile: sum(W[:, i] for i, k in enumerate(KNOCHEN) if k.startswith(teile))


def spiegeln(v, N):
    s = np.where(v[:, :1] >= 0, 1, -1) * [1, 0, 0] + [0, 1, 1]; return v * s, N * s


# Jeder Netzpunkt bekommt seine Stelle am Anatomiemodell. Relief = wie weit der Muskel dort über seine Umgebung ragt
arm_, uarm_, bein_ = (glatt(anteil(W, k)[:, None], q)[:, 0] for k, q in ((('oa', 'ua', 'hand'), 2), (('ua', 'hand'), 2), (('os', 'us', 'fuss', 'zehen'), 4)))
anatomie.profil(v, arm_); ORT = np.concatenate([*anatomie.abbilden(*spiegeln(v, normalen(glatt(v, 3))), arm_, uarm_, bein_, G), arm_[:, None]], 1)
glocke = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
gilt = glocke((np.interp(v[:, 2], [-.02, .03, .10], [.765, .735, .675]) - v[:, 1]) / .04) * (1 - glocke(anteil(W, ('hand',)) * 1.6)) * glocke((v[:, 1] + .735) / .07); gilt[KOERPER:] = 0
knie_ = (np.abs(v - np.sign(v[:, :1]) * [1, 0, 0] * G('lowerleg01')[0] * [1, 0, 0] - G('lowerleg01') * [0, 1, 0])[:, 1]); gilt *= 1 - .72 * np.exp(-(knie_ / .050) ** 2) * (bein_ > .5) * glocke((v[:, 2] - .0) / .04 + .5)  # Kniescheibe: glatte Haut


ab = AT.schauen(ORT[:, :3], einh(ORT[:, 3:6]), ORT[:, 6] > .5)[1]; ab = np.clip(ab, np.median(ab) - .05, .035); tief = glatt(ab[:, None], 14)[:, 0]
# ---------- Verfeinern (Catmull-Clark). figur.js rechnet genau dieselbe Reihenfolge nach ----------
quads0 = quads.copy(); n0 = n; kanten = {}
for f, q in enumerate(quads.tolist()):
    for a in range(4):
        k = (min(q[a], q[(a + 1) % 4]), max(q[a], q[(a + 1) % 4])); kanten.setdefault(k, []).append(f)
nr = {k: n + i for i, k in enumerate(kanten)}; K = np.array(list(kanten)); m = len(K)
rand = np.zeros(n, bool); [rand.__setitem__(list(k), True) for k, f in kanten.items() if len(f) != 2]
val = np.bincount(K.ravel(), minlength=n)[:, None]


def verfeinern(v):
    fl = v[quads0].mean(1); kp = np.array([(v[a] + v[b] + fl[f[0]] + fl[f[1]]) / 4 if len(f) == 2 else (v[a] + v[b]) / 2 for (a, b), f in kanten.items()]); Fs = np.zeros_like(v); Ks = np.zeros_like(v)
    for a in range(4): np.add.at(Fs, quads0[:, a], fl)
    for a in range(2): np.add.at(Ks, K[:, a], (v[K[:, 0]] + v[K[:, 1]]) / 2)
    return np.concatenate([np.where(rand[:, None], v, (Fs / val + 2 * Ks / val + (val - 3) * v) / val), kp, fl])


mitteln = lambda Z: np.concatenate([Z, Z[K].mean(1), Z[quads0].mean(1)]); neu = []
for f, q in enumerate(quads.tolist()):
    e = [nr[(min(q[a], q[(a + 1) % 4]), max(q[a], q[(a + 1) % 4]))] for a in range(4)]
    neu += [[q[a], e[a], n + m + f, e[a - 1]] for a in range(4)]
v0, W0, gilt0, E0 = v.copy(), W, gilt, E; v = verfeinern(v0); GES = verfeinern(GES) if FRAU else v; W = mitteln(W); ORT, tief, gilt = mitteln(ORT), mitteln(tief[:, None])[:, 0], mitteln(gilt[:, None])[:, 0]
quads = np.array(neu); n = len(v); tri = np.concatenate([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]])
E = np.concatenate([quads[:, [a, (a + 1) % 4]] for a in range(4)]); E = np.concatenate([E, E[:, ::-1]]); grad = np.bincount(E[:, 0], minlength=n)
ist_auge = np.concatenate([np.arange(n0) >= KOERPER, (K >= KOERPER).all(1), (quads0 >= KOERPER).all(1)])
