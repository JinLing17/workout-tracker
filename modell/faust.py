"""Faust, die eine Stange wirklich umschließt: jedes Fingerglied liegt an, der Daumen schließt von der Gegenseite über den Zeigefinger"""
import numpy as np
from scipy.optimize import least_squares

UEBER, WINKEL = .5, 68  # wie weit die Daumenkuppe vom Zeige- zum Mittelfinger reicht, und wo sie um die Stange herum liegt
WEIT = .4  # wie ungern sich der Daumen im Grundgelenk dreht
STANGE = .015  # Halbmesser der Stange in der Hand
VOR = -.027  # Lage der Stange gegen das Grundgelenk des Mittelfingers, in Richtung der Finger
SCHRAEG = .6  # 0 = Stange rechtwinklig zur Hand, 1 = genau entlang der Knöchel
SCHMAL = .84  # beim Zugreifen rücken die Knöchel zusammen
ENG = .0178  # Abstand der Finger voneinander: sie liegen an der Stange dicht aneinander
DRUCK = 50  # die Stange drückt sich in die Ballen: so viel Prozent der Handfläche liegen frei
einh = lambda a: a / (np.linalg.norm(a) + 1e-12)


def drehung(achse, w):
    x, y, z = einh(np.asarray(achse, float)); c, s = np.cos(w), np.sin(w); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + s * K + (1 - c) * K @ K


def abstand(P, a, b):
    """Abstand der Punkte P von der Strecke a-b"""
    t = np.clip((P - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(P - a - t[:, None] * (b - a), axis=1)


def richtung(kn, s):
    """Richtung der Hand vom Handgelenk aus. Die Stange liegt quer dazu und damit, wie in echt, leicht schräg auf dem Handteller entlang der Knöchel"""
    g = lambda k, e=0: np.array(kn[f'{k}.{s}'][e], float); d = einh(g('finger3-1') - g('wrist')); q = einh(g('finger5-1') - g('finger2-1')); return einh(d - SCHRAEG * (d @ q) * q)


def faust(v, kn, gew, s, melden=print):
    """Beugt die Finger der Seite s. Gibt die neuen Punkte und die Lage der Stange zurück: Abstand vom Handgelenk in Richtung der Hand, zur Handfläche hin und entlang der Stange bis zur Mitte der Finger"""
    n = len(v); g = lambda k, e=0: np.array(kn[f'{k}.{s}'][e], float); h = g('wrist'); d = richtung(kn, s); q = g('finger5-1') - g('finger2-1'); q = einh(q - d * (q @ d)); achse = q if s == 'L' else -q; pal = np.cross(achse, d)
    eben = lambda p: np.array([(p - h) @ d, (p - h) @ pal, (p - h) @ q]); tief = lambda p: np.stack([(p - h) @ d, (p - h) @ pal, (p - h) @ q], 1)
    gelenk = {(f, i): (eben(g(f'finger{f}-{i}')), eben(g(f'finger{f}-{i}', 1))) for f in range(1, 6) for i in (1, 2, 3)}; punkte = {}
    for f in range(1, 6):
        for i in (1, 2, 3): l = [(j, w) for j, w in gew.get(f'finger{f}-{i}.{s}', []) if j < n]; punkte[f, i] = np.array([j for j, _ in l]), np.array([w for _, w in l])
    u = tief(v); finger = np.zeros(n)
    for j, w in punkte.values(): finger[j] += w
    # Knöchelreihe zusammenrücken: die Finger wandern als Ganzes, der Handteller wird zu ihnen hin schmaler
    mq = np.mean([gelenk[f, 1][0][2] for f in range(2, 6)]); weg = {f: (SCHMAL - 1) * (gelenk[f, 1][0][2] - mq) for f in range(2, 6)}; daum = np.zeros(n); schub = np.zeros(n)
    for (f, i), (j, w) in punkte.items():
        if f == 1: daum[j] += w
        else: schub[j] += w * weg[f]
    x = np.clip((u[:, 0] - .025) / .07, 0, 1); x = x * x * (3 - 2 * x); u = u.copy(); u[:, 2] += schub + (1 - finger).clip(0) * (SCHMAL - 1) * x * (u[:, 2] - mq)
    for f in range(2, 6):
        for i in (1, 2, 3): gelenk[f, i] = tuple(p + [0, 0, weg[f]] for p in gelenk[f, i])
    kette = lambda drs, f: _kette(gelenk, drs, f)

    def beugen(f, drs):
        """Haut des Fingers f nach den drei Drehungen, in Koordinaten der Hand"""
        neu = np.zeros_like(u); su = np.zeros(n)
        for i, (R, t) in zip((1, 2, 3), kette(drs, f)): j, w = punkte[f, i]; neu[j] += w[:, None] * (u[j] @ R.T + t); su[j] += w
        return neu + u * (1 - su)[:, None]

    # Stange auf die Handfläche legen
    x = gelenk[3, 1][0][0] + VOR; hand = (finger < .15) & (u[:, 0] > x - .035) & (u[:, 0] < x + .02) & (u[:, 1] > 0) & (u[:, 2] > gelenk[2, 1][0][2] - .005) & (u[:, 2] < gelenk[5, 1][0][2] + .005)
    y = np.percentile([p[1] + np.sqrt(STANGE ** 2 - (p[0] - x) ** 2) for p in u[hand] if abs(p[0] - x) < STANGE], DRUCK); c = np.array([x, y])
    # Finger: jedes Glied berührt die Stange. Dicke der Glieder am Netz nachgemessen
    aus = u.copy(); lage = {}; Z = np.array([0, 0, 1.]); mitte_q = np.mean([gelenk[f, 1][0][2] for f in range(2, 6)]); neigen = lambda a: drehung([0, 1, 0], -a)
    for f in range(2, 6):
        rho = np.full(3, STANGE + .009); ruhe = [np.arctan2(*(b - a)[[1, 0]]) for a, b in (gelenk[f, i] for i in (1, 2, 3))]; steil = [np.arctan2((b - a)[2], np.linalg.norm((b - a)[:2])) for a, b in (gelenk[f, i] for i in (1, 2, 3))]; a, b = gelenk[f, 1]
        rein = [np.arcsin(np.clip((mitte_q + (f - 3.5) * ENG - a[2]) / np.linalg.norm(b - a), -.25, .25)), 0, 0]  # ab dem Knöchel zusammen, danach gleichlaufend
        for _ in range(12):
            p = gelenk[f, 1][0][:2]; w = []; vorher = 0
            for i in range(3):
                z = c - p; w.append(max(np.arctan2(z[1], z[0]) % (2 * np.pi) - np.arcsin(min(rho[i] / np.linalg.norm(z), 1)), vorher)); vorher = w[-1]; a, b = gelenk[f, i + 1]; p = p + np.linalg.norm(b - a) * np.cos(rein[i]) * np.array([np.cos(w[-1]), np.sin(w[-1])])
            r = np.array(w) - ruhe; ganz = [drehung(Z, w[i]) @ neigen(rein[i] - steil[i]) @ drehung(Z, -ruhe[i]) for i in range(3)]; drs = [ganz[0], ganz[0].T @ ganz[1], ganz[1].T @ ganz[2]]; b = beugen(f, drs)
            for i in range(3): j, g_ = punkte[f, i + 1]; j = j[g_ > .8]; rho[i] = np.clip(rho[i] + .7 * (STANGE + .0003 - np.linalg.norm(b[j, :2] - c, axis=1).min()), STANGE + .003, STANGE + .014)
        m = np.zeros(n)
        for i in (1, 2, 3): m[punkte[f, i][0]] = 1
        aus = np.where(m[:, None] > 0, b + (aus - u), aus); lage[f] = [(R @ gelenk[f, i][0] + t, R @ gelenk[f, i][1] + t) for i, (R, t) in zip((1, 2, 3), kette(drs, f))]; melden(s, 'Finger', f, 'Beugung', np.degrees([r[0], r[1] - r[0], r[2] - r[1]]).round())
    # Daumen: um die andere Seite der Stange, dann quer über Zeige- und Mittelfinger. Die Kuppe drückt auf die Finger
    a, b = gelenk[1, 1]; e = [einh(gelenk[1, i][1] - gelenk[1, i][0]) for i in (1, 2, 3)]; beug = einh(np.cross(e[0], e[1])); ziel_q = lage[2][2][0][2] * (1 - UEBER) + lage[3][2][0][2] * UEBER; t3 = np.linspace(0, 1, 5)[:, None]
    def daumen(z): return [drehung([1, 0, 0], z[0]) @ drehung([0, 1, 0], z[1]) @ drehung([0, 0, 1], z[2]), drehung(beug, z[3]), drehung(beug, z[4])]

    def fehler(z):
        K = [(R @ gelenk[1, i][0] + t, R @ gelenk[1, i][1] + t) for i, (R, t) in zip((1, 2, 3), kette(daumen(z), 1))]; P = np.concatenate([k[0] + t3 * (k[1] - k[0]) for k in K[1:]]); r = np.linalg.norm(P[:, :2] - c, axis=1)
        eng = [np.minimum(abstand(P, *k) - .0185, 0) for f in (2, 3) for k in lage[f]]; kuppe = K[2][1]; w = np.arctan2(kuppe[1] - c[1], kuppe[0] - c[0])
        return np.concatenate([30 * np.minimum(r - STANGE - .0105, 0) / .01, 30 * np.concatenate(eng) / .01, [2 * (min(abstand(P[-2:].mean(0)[None], *k)[0] for f in (2, 3) for k in lage[f]) - .0185) / .004, 2 * (w - np.radians(WINKEL)), 2 * (kuppe[2] - ziel_q) / .008], WEIT * np.array(z[:3]), 6 * np.minimum(z[3:], 0), .25 * np.array(z[3:]), 6 * np.maximum(np.array(z[3:]) - 1.3, 0)])
    beste = min((least_squares(fehler, z0) for z0 in ([0, 0, 0, .3, .3], [.6, 0, 0, .5, .5], [-.6, 0, 0, .5, .5], [0, .6, 0, .5, .5], [0, -.6, 0, .5, .5], [0, 0, .6, .5, .5], [0, 0, -.6, .5, .5])), key=lambda r: r.cost); b = beugen(1, daumen(beste.x)); m = np.zeros(n)
    for i in (1, 2, 3): m[punkte[1, i][0]] = 1
    aus = np.where(m[:, None] > 0, b + (aus - u), aus); j, g_ = punkte[1, 3]; melden(s, 'Daumen', np.degrees(beste.x).round(), 'Fehler', round(beste.cost, 2), 'Abstand Haut', (np.linalg.norm(aus[j[g_ > .8], :2] - c, axis=1).min() - STANGE).round(4))
    return h + aus[:, :1] * d + aus[:, 1:2] * pal + aus[:, 2:] * q, np.append(c, np.mean([(l[1][0] + l[1][1])[2] / 2 for l in lage.values()]))


def _kette(gelenk, drs, f):
    R, t, l = np.eye(3), np.zeros(3), []
    for i, D in zip((1, 2, 3), drs): a = gelenk[f, i][0]; o = R @ a + t; R = R @ D; t = o - R @ a; l.append((R, t))
    return l
