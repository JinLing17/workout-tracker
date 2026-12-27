"""Erzeugt prototype/figur-modell.js: Körper, Knochengewichte, Muskelzonen. Aufruf: python modell/bauen.py"""
import base64, json, re, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from lesen import KNOCHEN, laden, ziel

MUSKELN = 'bo bm bu dv ds dh rota to tm tu lat uruecken bl bk bra tl ts td brr fb fs ao au obl hueftb rf vl vm adduktoren gm gd bf se ga so ti sa tmj sar'.split()
v, quads, kn, gew = laden()
n = max(max(f) for f in quads) + 1
v = v[:n].copy(); quads = np.array(quads)
einh = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)


def drehung(achse, w):
    x, y, z = einh(np.array(achse, float)); c, s = np.cos(w), np.sin(w); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + s * K + (1 - c) * K @ K


W = np.zeros((n, len(KNOCHEN)))
for b, l in gew.items():
    for i, w in l:
        if i < n: W[i, KNOCHEN.index(ziel(b))] += w

# ---------- Statur: breitere Schultern, kräftigere Arme und Beine, schmaleres Becken ----------
BREIT = .024
arm = {s: sum(W[:, KNOCHEN.index(k + s)] for k in ('oa1', 'oa2', 'ua1', 'ua2', 'hand')) + .5 * W[:, KNOCHEN.index('schulter' + s)] for s in 'LR'}
alt = v.copy()
for s, m in (('L', 1), ('R', -1)):
    for teile, a, b, f in ((('oa1', 'oa2'), 'upperarm01', 'lowerarm01', 1.32), (('ua1', 'ua2'), 'lowerarm01', 'wrist', 1.22), (('hand',), 'wrist', 'finger3-1', 1.08), (('os1', 'os2'), 'upperleg01', 'lowerleg01', 1.12), (('us1',), 'lowerleg01', 'foot', 1.14), (('us2',), 'lowerleg01', 'foot', 1.16)):
        w = sum(W[:, KNOCHEN.index(k + s)] for k in teile); c = kn[f'{a}.{s}'][0]; d = einh(kn[f'{b}.{s}'][0] - c); q = alt - c; q = q - (q @ d)[:, None] * d
        v += (w * (f - 1))[:, None] * q
    v[:, 0] += m * BREIT * arm[s]
for k, fx, fz in (('becken', .92, 1.0), ('bauch', 1.0, 1.05), ('brust', 1.10, 1.10), ('schulterL', 1.05, 1.12), ('schulterR', 1.05, 1.12), ('hals', 1.24, 1.2)):
    w = W[:, KNOCHEN.index(k)]; v[:, 0] += w * (fx - 1) * alt[:, 0]; v[:, 2] += w * (fz - 1) * (alt[:, 2] - .01)
# Brust flacher und kantiger, Hüftspeck weg
bw_ = np.zeros(n)
for s in 'LR':
    for i, w in gew[f'breast.{s}']:
        if i < n: bw_[i] += w
v[:, 0] *= 1 - .10 * np.exp(-((alt[:, 1] - .105) / .045) ** 2) * (W[:, KNOCHEN.index('becken')] + W[:, KNOCHEN.index('bauch')])
for k, (h, e, vater) in list(kn.items()):
    if k[-2:] in ('.L', '.R') and re.match('upperarm|lowerarm|wrist|metacarpal|finger', k): kn[k] = (h + [BREIT * (1 if k[-1] == 'L' else -1), 0, 0], e + [BREIT * (1 if k[-1] == 'L' else -1), 0, 0], vater)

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


bs = np.clip(glatt(bw_[:, None], 10), 0, 1); v += (glatt(v, 160) - v) * np.clip(bs * 1.6, 0, 1) * .9  # Brust ruhig und flach
v[:, 2] -= .010 * bs[:, 0]
N = normalen(v)
rumpf = ~np.char.startswith(haupt, 'hand') & ~np.char.startswith(haupt, 'fuss') & ~np.char.startswith(haupt, 'zehen') & (haupt != 'kopf')
maske = glatt(rumpf.astype(float)[:, None], 8)[:, 0]
tief = ((glatt(v, 14) - v) * N).sum(1)
v -= N * np.clip(tief, -.006, .006)[:, None] * .9 * maske[:, None]  # Muskeln etwas stärker herausarbeiten
N = normalen(v)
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
rumpf = ~np.isin(np.char.rstrip(haupt, 'LR'), ['hand', 'fuss', 'zehen', 'kopf']); N = normalen(v)
kehle = sum(((glatt(v, k) - v) * N).sum(1) / (np.abs(((glatt(v, k) - v) * N).sum(1)[rumpf]).std() * 2.5) for k in (6, 30)) / 2
kehle = np.clip(kehle, -1, 1)

# ---------- Muskelzonen (linke Seite gerechnet, rechts gespiegelt) ----------
G = lambda name: kn[name + '.L'][0]
P = v * [1, 1, 1]; seite = np.where(P[:, 0] >= 0, 1, -1); P = P * np.stack([seite, np.ones(n), np.ones(n)], 1); NN = N * np.stack([seite, np.ones(n), np.ones(n)], 1)
teil = np.array([h[:-1] if h[-1] in 'LR' else h for h in haupt])
mus = np.full(n, 255, np.uint8)


def setze(m, wo): mus[wo] = MUSKELN.index(m)


def um(a, b, vorn):
    """Lage um einen Knochen: Anteil der Länge und Winkel in Grad (0 = vorn, + = außen)"""
    d = einh(b - a); f = einh(vorn - d * (vorn @ d)); s = np.cross(f, d); s = s if s[0] > 0 else -s
    r = P - a; return (r @ d) / np.linalg.norm(b - a), np.degrees(np.arctan2(r @ s, r @ f))


x, y, z = P.T; vorn = NN[:, 2] > 0
R = np.isin(teil, ['becken', 'bauch', 'brust', 'schulter', 'hals', 'os1', 'oa1'])
T = np.isin(teil, ['becken', 'bauch', 'brust', 'schulter'])
setze('obl', T & (y > .09) & (y < .30) & (NN[:, 2] > -.45) & (x > .055))
setze('ao', T & vorn & (x < .068) & (y > .20) & (y < .345)); setze('au', T & vorn & (x < .062) & (y > .03) & (y <= .20))
setze('sa', T & (NN[:, 2] > -.35) & (x > .105) & (y > .25) & (y < .385))
setze('bu', T & vorn & (x > .008) & (x < .165) & (y > .345) & (y <= .385)); setze('bm', T & vorn & (x > .008) & (x < .175) & (y > .385) & (y <= .455)); setze('bo', T & vorn & (x > .008) & (x < .15) & (y > .455) & (y <= .515))
h = T & ~vorn
setze('uruecken', h & (x < .062) & (y > .075) & (y < .30))
setze('lat', h & (((x >= .062) & (y > .17) & (y < .42)) | ((x >= .045) & (y >= .30) & (y < .37))) & (NN[:, 2] < -.12))
setze('tu', h & (x < .05 + np.clip((y - .28) * .35, 0, .05)) & (y >= .28) & (y < .39)); setze('tm', h & (x < .095) & (y >= .39) & (y < .485))
setze('tmj', h & (x >= .10) & (y >= .385) & (y < .435)); setze('rota', h & (x >= .095) & (y >= .435) & (y < .505))
setze('to', np.isin(teil, ['brust', 'schulter', 'hals']) & (y >= .485) & (y < .64) & (NN[:, 2] < .35) & (x < .15) & ~((x >= .095) & (y < .505)))
bein = np.isin(teil, ['becken', 'os1', 'os2'])
setze('gd', bein & (y > .045) & (y < .135) & (x > .075) & (NN[:, 2] < .25)); setze('gm', bein & ~vorn & (y > -.075) & (y <= .085) & (NN[:, 2] < -.05))

t, w = um(G('upperleg01'), G('lowerleg01'), np.array([0, 0, 1.])); o = np.isin(teil, ['os1', 'os2']) & (mus != MUSKELN.index('gm')) & (mus != MUSKELN.index('gd'))
q = o & (t > .1) & (t < .97)
setze('adduktoren', q & (w < -34) & (w > -140) & (t < .68)); setze('vl', q & (w >= 20) & (w < 112) & (t < .92)); setze('rf', q & (w > -36) & (w < 20) & (t < .84)); setze('vm', q & (w <= -10) & (w > -95) & (t > .60) & (t < .93))
setze('sar', q & (w < -28) & (w > -42) & (t < .6)); setze('bf', q & (w >= 112) & (t > .2)); setze('bf', q & (w >= 170)); setze('se', q & (w <= -132) & (t > .2))
setze('hueftb', o & (t > -.05) & (t < .16) & (np.abs(w) < 50))
t, w = um(G('lowerleg01'), G('foot'), np.array([0, 0, 1.])); u = np.isin(teil, ['us1', 'us2']) & (t > .06)
setze('ti', u & (w > -8) & (w < 62) & (t < .82)); setze('so', u & (np.abs(w) >= 62) & (t < .78)); setze('ga', u & (np.abs(w) > 98) & (t < .52))

a, b, c = G('upperarm01'), G('lowerarm01'), G('wrist'); t, w = um(a, b, c - b)
o = np.isin(teil, ['oa1', 'oa2']) & (t > .30) & (t < .97)
setze('bl', o & (w >= 0) & (w < 58)); setze('bk', o & (w < 0) & (w > -62)); setze('bra', o & (w >= 58) & (w < 92) & (t > .45)); setze('ts', o & (w >= 92) & (w < 165)); setze('ts', o & (w >= 58) & (w < 92) & (t <= .45))
setze('tl', o & ((w >= 165) | (w <= -95))); setze('td', o & (w <= -62) & (w > -125) & (t > .55))
d = np.isin(teil, ['oa1', 'oa2', 'schulter']) & (t > -.28) & (t < .50) & (x > .135); vz = NN[:, 2]
aussen = einh(P - (a + .15 * (b - a))); k = .60 - .22 * np.abs(aussen[:, 2]); d &= (t < k) & (NN[:, 0] > -.25)
setze('ds', d); setze('dv', d & (vz > .60)); setze('dh', d & (vz < -.60))
quer = G('finger5-1') - G('finger2-1'); hand = G('finger3-1') - c; innen = np.cross(quer, hand); innen = innen if innen[1] < 0 else -innen
t, w = um(b, c, innen); u = np.isin(teil, ['ua1', 'ua2']) & (t > .0) & (t < .82)
setze('fs', u); setze('fb', u & (np.abs(w) < 88)); zeige = -quer; L = P - b
dd = einh(c - b); r = L - (L @ dd)[:, None] * dd; setze('brr', u & (einh(r) @ einh(zeige - dd * (zeige @ dd)) > .72) & (t < .6))

# Hose: Becken bis Mitte Oberschenkel, weich auslaufend
t, _ = um(G('upperleg01'), G('lowerleg01'), np.array([0, 0, 1.])); hose = ((teil == 'becken') & (y < .095)) | (np.isin(teil, ['os1', 'os2', 'becken', 'bauch']) & (y < .095) & (t < .42))

gel = {'becken': (kn['upperleg01.L'][0] + kn['upperleg01.R'][0]) / 2, 'bauch': kn['spine04'][0], 'brust': kn['spine03'][1], 'hals': kn['neck01'][0], 'kopf': kn['head'][0], 'scheitel': kn['head'][1]}
for s in 'LR':
    g = lambda k, e=0: kn[f'{k}.{s}'][e]
    gel |= {'schulter' + s: g('clavicle'), 'oa' + s: g('upperarm01'), 'ua' + s: g('lowerarm01'), 'hand' + s: g('wrist'), 'quer' + s: g('finger5-1') - g('finger2-1'), 'knoechel' + s: g('finger3-1'), 'os' + s: g('upperleg01'), 'us' + s: g('lowerleg01'), 'fuss' + s: g('foot'), 'zehen' + s: g('toe1-1')}
S = float(np.abs(grob['v']).max()); b64 = lambda a: base64.b64encode(a.tobytes()).decode()
stoff = np.round(glatt(hose.astype(float)[:, None], 6)[:, 0] * 255)
aus = dict(n=len(grob['v']), fein=n, skala=S, knochen=KNOCHEN, muskeln=MUSKELN, boden=float(v[:, 1].min()), gelenke={k: [round(float(q), 4) for q in p] for k, p in gel.items()},
           pos=b64(np.round(grob['v'] / S * 32767).astype('<i2')), quads=b64(grob['quads'].astype('<u2')), bi=b64(grob['bi'].astype(np.uint8)), bw=b64(np.round(grob['bw'] * 255).astype(np.uint8)), mus=b64(mus), kehle=b64(np.round((kehle + 1) * 127).astype(np.uint8)), hose=b64(stoff.astype(np.uint8)))
ziel_ = Path(__file__).parent.parent / 'prototype' / 'figur-modell.js'
ziel_.write_text('/* Erzeugt von modell/bauen.py aus dem MakeHuman-Modell (CC0). Nicht von Hand ändern. */\nwindow.KOERPER=' + json.dumps(aus, separators=(',', ':')) + ';\n', encoding='utf-8')
print(ziel_.stat().st_size // 1024, 'KB; Punkte je Muskel:', {m: int((mus == i).sum()) for i, m in enumerate(MUSKELN)})
