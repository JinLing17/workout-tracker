"""Erzeugt prototype/figur-modell.js: Körper, Knochengewichte, Muskelzonen. Aufruf: python modell/bauen.py"""
import base64, io, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, str(Path(__file__).parent))
from lesen import KNOCHEN, laden, ziel
from muskeln import MUSKELN, felder, rauschen

v, quads, kn, gew, vt, uvq, KOERPER = laden()
n = len(v); quads = np.array(quads)
HAAR = ([-.12, -.03, .02, .06, .11, .16], [.785, .797, .835, .848, .882, .890])  # Haaransatz: Höhe je Tiefe (hinten -> vorn)
BRAUE = (.030, .839)
einh = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)


def drehung(achse, w):
    x, y, z = einh(np.array(achse, float)); c, s = np.cos(w), np.sin(w); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + s * K + (1 - c) * K @ K


W = np.zeros((n, len(KNOCHEN)))
for b, l in gew.items():
    for i, w in l:
        if i < n: W[i, KNOCHEN.index(ziel(b))] += w

# ---------- Faust: Fingerglieder beugen ----------
for s in 'LR':
    quer = kn[f'finger5-1.{s}'][0] - kn[f'finger2-1.{s}'][0]
    for f in range(1, 6):
        A, neu = [], np.zeros_like(v); summe = np.zeros(n); R, t = np.eye(3), np.zeros(3)
        for g, grad in zip((1, 2, 3), ((12, 25, 30) if f == 1 else (62, 78, 50))):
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


G = lambda name: kn[name + '.L'][0]
anteil = lambda W, teile: sum(W[:, i] for i, k in enumerate(KNOCHEN) if k.startswith(teile))


def spiegeln(v, N):
    s = np.where(v[:, :1] >= 0, 1, -1) * [1, 0, 0] + [0, 1, 1]; return v * s, N * s


# Muskelwölbung auch im groben Netz, damit der Umriss stimmt
N = normalen(v); h = felder(*spiegeln(v, normalen(glatt(v, 3))), anteil(W, ('oa', 'ua', 'hand')), anteil(W, ('ua', 'hand')), G)[1]
v = v + N * (glatt(h[:, None], 2) - .0015) * .8 * (h[:, None] > 0)
N = normalen(v)
augen = [v[KOERPER:][s * v[KOERPER:, 0] > 0].mean(0) for s in (1, -1)]
# ---------- Verfeinern (Catmull-Clark). figur.js rechnet genau dieselbe Reihenfolge nach ----------
grob = dict(v=v.copy(), quads=quads.copy(), bi=bi, bw=bw)
kanten = {}
for f, q in enumerate(quads.tolist()):
    for a in range(4):
        k = (min(q[a], q[(a + 1) % 4]), max(q[a], q[(a + 1) % 4])); kanten.setdefault(k, []).append(f)
nr = {k: n + i for i, k in enumerate(kanten)}; K = np.array(list(kanten)); m = len(K); fl = v[quads].mean(1)
kp = np.array([(v[a] + v[b] + fl[f[0]] + fl[f[1]]) / 4 if len(f) == 2 else (v[a] + v[b]) / 2 for (a, b), f in kanten.items()])
rand = np.zeros(n, bool); [rand.__setitem__(list(k), True) for k, f in kanten.items() if len(f) != 2]
val = np.bincount(K.ravel(), minlength=n)[:, None]; Fs = np.zeros_like(v); Ks = np.zeros_like(v)
for a in range(4): np.add.at(Fs, quads[:, a], fl)
for a in range(2): np.add.at(Ks, K[:, a], (v[K[:, 0]] + v[K[:, 1]]) / 2)
vp = np.where(rand[:, None], v, (Fs / val + 2 * Ks / val + (val - 3) * v) / val)
v = np.concatenate([vp, kp, fl]); W = np.concatenate([W, W[K].mean(1), W[quads].mean(1)])
neu = []
for f, q in enumerate(quads.tolist()):
    e = [nr[(min(q[a], q[(a + 1) % 4]), max(q[a], q[(a + 1) % 4]))] for a in range(4)]
    neu += [[q[a], e[a], n + m + f, e[a - 1]] for a in range(4)]
quads = np.array(neu); n = len(v); bi, bw = vier(W); haupt = np.array([KNOCHEN[i] for i in bi[:, 0]])
tri = np.concatenate([quads[:, [0, 1, 2]], quads[:, [0, 2, 3]]])
E = np.concatenate([quads[:, [a, (a + 1) % 4]] for a in range(4)]); E = np.concatenate([E, E[:, ::-1]]); grad = np.bincount(E[:, 0], minlength=n)

# ---------- Oberflächenbild: Muskelnummer, Höhe, Vertiefung (halbe Größe) und Zeichnung (Fasern, Sehnen, Haar, volle Größe) ----------
B = 2048; HMAX = .009; N = normalen(glatt(v, 4))
vk = vt[uvq]; mitte = vk.mean(1); ecken = np.concatenate([np.stack([vk[:, a], (vk[:, a] + vk[:, (a + 1) % 4]) / 2, mitte, (vk[:, a - 1] + vk[:, a]) / 2], 1)[:, None] for a in range(4)], 1).reshape(-1, 4, 2) * B - .5
bild = np.zeros((B, B, 10)); da = np.zeros((B, B), bool)
ist_auge = np.concatenate([np.arange(len(grob['v'])) >= KOERPER, (K >= KOERPER).all(1), (grob['quads'] >= KOERPER).all(1)]).astype(float)[:, None]; aw, uw = anteil(W, ('oa', 'ua', 'hand')), anteil(W, ('ua', 'hand')); umgebung = glatt(felder(*spiegeln(v, N), aw, uw, G)[1][:, None], 7)  # mittlere Höhe ringsum, auf dem Netz gerechnet (keine Bildnähte)
werte = np.concatenate([v, N, aw[:, None], uw[:, None], umgebung, ist_auge], 1)
for q, e in zip(quads, ecken):
    for k in ((0, 1, 2), (0, 2, 3)):
        a, b, c = e[list(k)]; D = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(D) < 1e-9: continue
        x0, y0 = np.maximum(np.floor(np.minimum(np.minimum(a, b), c)).astype(int), 0); x1, y1 = np.minimum(np.ceil(np.maximum(np.maximum(a, b), c)).astype(int), B - 1)
        yy, xx = np.mgrid[y0:y1 + 1, x0:x1 + 1]; u = ((xx - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (yy - a[1])) / D; w = ((b[0] - a[0]) * (yy - a[1]) - (xx - a[0]) * (b[1] - a[1])) / D
        m_ = (u >= -.001) & (w >= -.001) & (u + w <= 1.001)
        if m_.any(): A, Bq, C = werte[q[list(k)]]; bild[yy[m_], xx[m_]] = A + u[m_][:, None] * (Bq - A) + w[m_][:, None] * (C - A); da[yy[m_], xx[m_]] = True
T = bild[da]; Pm, Nm = spiegeln(T[:, :3], T[:, 3:6]); nr, h, tiefe, zweite, fas = felder(Pm, Nm, T[:, 6], T[:, 7], G, True); nr = np.where(nr == 255, 63, nr)
nah = ndimage.distance_transform_edt(~da, return_distances=False, return_indices=True); fuellen = lambda z: z[tuple(nah)]
voll = lambda w: (lambda z: (z.__setitem__(da, w), z)[1])(np.zeros((B, B))); weich = lambda z, r: ndimage.gaussian_filter(fuellen(z), r)
H = weich(voll(h), 5); kehle = np.clip((voll(T[:, 8]) - H) / .0045, 0, 1) ** 1.2
RGB = np.stack([fuellen(voll(nr)), np.clip(H / HMAX, 0, 1) * 255, fuellen(kehle * 255)], 2)[::2, ::2]
puffer = io.BytesIO(); Image.fromarray(np.round(RGB).astype(np.uint8)).save(puffer, 'PNG', optimize=True)

# Zeichnung wie im Anatomiebild: Muskel mittelgrau mit feinen Fasern und dunklem Rand, Sehnen und Haut hell
x, y, z = Pm.T; naht = (tiefe - zweite) / 2; aussen = tiefe + .008; glocke = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
m_ = glocke(aussen / .009) * glocke((.735 - y) / .03) * np.maximum(glocke((x - .012) / .02), glocke((y - .085) / .03))  # zu Sehnen, Kiefer und Schritt weich auslaufend
ton = (.79 + .62 * (fas - .5)) * (1 - .52 * np.exp(-naht / .0013) - .22 * np.exp(-naht / .006)) * (.93 + .1 * np.clip(naht / .02, 0, 1))
ton = ton * m_ + .92 * (1 - m_)
haar = np.interp(z, HAAR[0], HAAR[1]); kante = np.clip((y - haar + .10 * np.clip(x - .035, 0, 1) * (z > .08)) / .016 + .5, 0, 1) * (y > .78); ton = ton * (1 - kante) + (.17 + .16 * rauschen(x * 900, y * 160 + z * 500)) * kante
braue = np.exp(-(((x - BRAUE[0]) / .017) ** 4 + ((y - BRAUE[1] + 9 * (x - BRAUE[0]) ** 2) / .0036) ** 2)) * (z > .08); ton *= 1 - .65 * braue
r_ = np.hypot(x - augen[0][0], y - augen[0][1])
A_ = np.where(r_ < .0026, .06, np.where(r_ < .0062, .32, .95)); ton = np.where(T[:, 9] > .5, A_, ton)
Z = np.clip(ndimage.gaussian_filter(fuellen(voll(ton)), .7), 0, 1); zp = io.BytesIO(); Image.fromarray(np.round(Z * 255).astype(np.uint8)).save(zp, 'WEBP', quality=72, method=6)
uv_n = np.unique(uvq); uv_i = np.searchsorted(uv_n, uvq)

gel = {'becken': (kn['upperleg01.L'][0] + kn['upperleg01.R'][0]) / 2, 'bauch': kn['spine04'][0], 'brust': kn['spine03'][1], 'hals': kn['neck01'][0], 'kopf': kn['head'][0], 'scheitel': kn['head'][1]}
for s in 'LR':
    g = lambda k, e=0: kn[f'{k}.{s}'][e]
    gel |= {'schulter' + s: g('clavicle'), 'oa' + s: g('upperarm01'), 'ua' + s: g('lowerarm01'), 'hand' + s: g('wrist'), 'quer' + s: g('finger5-1') - g('finger2-1'), 'knoechel' + s: g('finger3-1'), 'os' + s: g('upperleg01'), 'us' + s: g('lowerleg01'), 'fuss' + s: g('foot'), 'zehen' + s: g('toe1-1')}
S = float(np.abs(grob['v']).max()); b64 = lambda a: base64.b64encode(a.tobytes()).decode()
aus = dict(n=len(grob['v']), fein=n, skala=S, knochen=KNOCHEN, muskeln=MUSKELN, boden=float(v[:, 1].min()), gelenke={k: [round(float(q), 4) for q in p] for k, p in gel.items()},
           pos=b64(np.round(grob['v'] / S * 32767).astype('<i2')), quads=b64(grob['quads'].astype('<u2')), bi=b64(grob['bi'].astype(np.uint8)), bw=b64(np.round(grob['bw'] * 255).astype(np.uint8)), hmax=HMAX, uv=b64(np.round(vt[uv_n] * 65535).astype('<u2')), uvq=b64(uv_i.astype('<u2')), bild=base64.b64encode(puffer.getvalue()).decode(), zeichnung=base64.b64encode(zp.getvalue()).decode())
ziel_ = Path(__file__).parent.parent / 'prototype' / 'figur-modell.js'
ziel_.write_text('/* Erzeugt von modell/bauen.py aus dem MakeHuman-Modell (CC0). Nicht von Hand ändern. */\nwindow.KOERPER=' + json.dumps(aus, separators=(',', ':')) + ';\n', encoding='utf-8')
print(ziel_.stat().st_size // 1024, 'KB, davon Bild', len(puffer.getvalue()) // 1024, 'KB, Zeichnung', len(zp.getvalue()) // 1024, 'KB; ohne Fläche:', [m for i, m in enumerate(MUSKELN) if not (nr == i).any()])
kopf = v[(v[:, 1] > .76)]; print('Kopf', kopf.min(0).round(3), kopf.max(0).round(3), 'Auge', np.round(augen, 3).tolist())
