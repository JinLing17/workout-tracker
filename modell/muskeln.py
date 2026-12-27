"""Muskelrelief: Umriss, Höhe und Name jedes Muskels auf der Ruhestellung.
Rumpf: Umrisse in Metern (x seitlich, y Höhe), je für vorn und hinten. Glieder: (Winkel in Grad, Anteil der Knochenlänge)."""
import numpy as np

MUSKELN = 'bo bm bu dv ds dh rota to tm tu lat uruecken bl bk bra tl ts td brr fb fs ao au obl hueftb rf vl vm adduktoren gm gd bf se ga so ti sa tmj sar'.split()
# (Muskel oder None, Höhe in mm, Breite des Anstiegs in mm, Umriss). Höhe 0: nur Farbe
VORN = [
    (None, 7, 30, [(.005, .608), (.05, .618), (.10, .626), (.168, .628), (.26, .56), (.26, .52), (.215, .508), (.18, .474), (.14, .443), (.09, .428), (.045, .432), (.005, .452)], ((0, 0.53), (0.26, 0.54))),
    ('bo', 0, 1, [(-.01, .62), (.05, .622), (.10, .63), (.168, .635), (.24, .60), (.20, .575), (.10, .568), (-.01, .562)]),
    ('bm', 0, 1, [(-.01, .562), (.10, .568), (.20, .575), (.26, .60), (.26, .51), (.215, .515), (.10, .487), (-.01, .495)]),
    ('bu', 0, 1, [(-.01, .495), (.10, .487), (.215, .515), (.22, .505), (.18, .468), (.14, .437), (.09, .422), (.045, .426), (-.01, .445)]),
    ('ao', 5, 15, [(.003, .424), (.03, .420), (.056, .405), (.064, .377), (.003, .381)], ((0.033, 0.43), (0.033, 0.37))),
    ('ao', 5.5, 16, [(.003, .375), (.065, .371), (.066, .322), (.003, .324)], ((0.033, 0.38), (0.033, 0.32))),
    ('ao', 5.5, 16, [(.003, .318), (.066, .316), (.064, .264), (.003, .265)], ((0.033, 0.32), (0.033, 0.26))),
    ('au', 4.5, 20, [(.002, .259), (.063, .258), (.058, .19), (.036, .11), (.002, .08)], ((0.033, 0.27), (0.02, 0.07))),
    ('obl', 4.5, 22, [(.071, .392), (.098, .368), (.125, .352), (.22, .345), (.22, .222), (.128, .212), (.072, .125), (.064, .185), (.071, .262)], ((0.16, 0.37), (0.07, 0.14))),
    ('sa', 4.5, 9, [(.128, .431), (.156, .452), (.176, .458), (.172, .440), (.150, .424), (.130, .417)], ((0.177, 0.452), (0.128, 0.422))),
    ('sa', 4.5, 9, [(.116, .412), (.146, .420), (.166, .433), (.162, .415), (.142, .399), (.118, .393)], ((0.167, 0.426), (0.116, 0.402))),
    ('sa', 4, 9, [(.104, .388), (.138, .394), (.154, .404), (.148, .386), (.130, .373), (.104, .370)], ((0.155, 0.398), (0.104, 0.379))),
    ('lat', 6, 14, [(.182, .468), (.225, .512), (.32, .52), (.32, .335), (.118, .334), (.138, .354), (.152, .376), (.168, .41)], ((0.25, 0.52), (0.14, 0.335))),
    ('gd', 3, 20, [(.124, .236), (.25, .24), (.25, .05), (.158, .05), (.140, .12)], ((.16, .24), (.17, .05))),
    ('to', 4, 14, [(.062, .76), (.056, .70), (.07, .668), (.10, .650), (.165, .645), (.21, .70), (.10, .76)], ((0.08, 0.76), (0.19, 0.66))),
    (None, 4, 9, [(.008, .622), (.028, .630), (.058, .70), (.060, .75), (.044, .75), (.030, .69)], ((0.015, 0.615), (0.052, 0.76))),
]
HINTEN = [
    (None, 6, 24, [(.004, .78), (.05, .78), (.06, .70), (.09, .70), (.26, .70), (.22, .640), (.133, .598), (.098, .552), (.064, .500), (.042, .435), (.007, .355)], ((0, 0.55), (0.24, 0.67))),
    ('to', 0, 24, [(.004, .78), (.05, .78), (.06, .70), (.09, .70), (.26, .70), (.22, .640), (.135, .600), (.06, .590), (.004, .585)]),
    ('tm', 0, 18, [(.004, .583), (.06, .588), (.128, .596), (.100, .556), (.060, .510), (.004, .500)]),
    ('tu', 0, 14, [(.004, .498), (.060, .508), (.044, .440), (.007, .362)]),
    ('rota', 6, 17, [(.136, .592), (.30, .54), (.30, .515), (.225, .508), (.17, .508), (.105, .504), (.082, .518), (.108, .555)], ((0.09, 0.52), (0.3, 0.53))),
    ('tmj', 5.5, 12, [(.098, .500), (.17, .504), (.30, .512), (.30, .492), (.235, .480), (.17, .470), (.112, .474)], ((0.1, 0.487), (0.3, 0.5))),
    ('lat', 7, 30, [(.106, .470), (.17, .466), (.235, .476), (.34, .49), (.34, .335), (.15, .335), (.10, .316), (.054, .285), (.036, .335), (.012, .358), (.048, .438), (.076, .500)], ((0.05, 0.3), (0.34, 0.45))),
    ('uruecken', 6, 16, [(.005, .354), (.031, .331), (.049, .284), (.047, .240), (.018, .216), (.005, .232)], ((0.015, 0.36), (0.025, 0.21))),
    ('obl', 4, 18, [(.060, .283), (.104, .311), (.15, .330), (.25, .335), (.25, .222), (.10, .252), (.062, .247)], ((0.2, 0.335), (0.08, 0.24))),
    ('gd', 5, 22, [(.045, .240), (.09, .246), (.25, .216), (.25, .118), (.125, .178), (.080, .215)], ((0.15, 0.245), (0.2, 0.11))),
    ('gm', 7, 36, [(.003, .222), (.040, .236), (.077, .211), (.122, .173), (.25, .11), (.25, .045), (.12, .036), (.05, .040), (.003, .055)], ((0.03, 0.235), (0.25, 0.07))),
]
OBERARM = [
    ('dv', 7, 22, [(-80, -.9), (46, -.9), (46, -.25), (66, .12), (73, .50), (44, .37), (10, .24), (-28, .15), (-80, .10)], ((0, -0.9), (73, 0.5))),
    ('ds', 7.5, 20, [(48, -.9), (112, -.9), (112, -.25), (104, .12), (84, .53), (75, .52), (68, .12), (48, -.25)], ((80, -0.9), (79, 0.53))),
    ('dh', 7, 22, [(114, -.9), (260, -.9), (260, .08), (165, .20), (126, .36), (86, .53), (106, .12), (114, -.25)], ((190, -0.9), (86, 0.53))),
    (None, 9, 26, [(-36, .20), (4, .24), (44, .38), (58, .60), (40, .88), (12, .99), (-14, .92), (-46, .74), (-56, .46)], ((-10, 0.18), (0, 1.0))),
    ('bl', 0, 1, [(5, .20), (46, .36), (60, .60), (42, .90), (11, 1.0), (5, .6)]),
    ('bk', 0, 1, [(5, .20), (5, .6), (11, 1.0), (-16, .94), (-50, .75), (-60, .46), (-38, .18)]),
    ('bra', 4, 9, [(62, .52), (80, .57), (84, .82), (62, 1.0), (43, .94), (61, .66)], ((66, 0.5), (60, 1.0))),
    ('ts', 7, 18, [(90, .52), (128, .37), (156, .30), (160, .60), (138, .74), (106, .82), (88, .74)], ((125, 0.33), (100, 0.82))),
    ('tl', 7, 22, [(164, .22), (200, .12), (252, .24), (268, .48), (246, .68), (206, .76), (164, .62)], ((205, 0.1), (205, 0.77))),
    ('td', 4, 12, [(250, .70), (270, .52), (292, .52), (298, .76), (268, .95), (236, .95), (230, .77)], ((270, 0.5), (250, 0.95))),
]
UNTERARM = [
    ('brr', 5, 12, [(42, -.12), (92, -.12), (99, .18), (86, .55), (62, .62), (44, .30)], ((68, -0.12), (74, 0.62))),
    ('fb', 4, 10, [(6, .02), (39, .02), (41, .32), (56, .64), (30, .70), (6, .66)], ((23, 0.02), (40, 0.68))),
    ('fb', 4.5, 13, [(3, .02), (3, .66), (-30, .72), (-82, .62), (-92, .30), (-85, .02)], ((-40, 0.02), (-25, 0.7))),
    ('fs', 4, 9, [(103, .0), (103, .22), (92, .58), (120, .66), (139, .30), (137, .0)], ((120, 0), (106, 0.66))),
    ('fs', 4, 9, [(141, .0), (142, .30), (126, .70), (165, .74), (185, .30), (182, .0)], ((162, 0), (145, 0.73))),
    ('fs', 4, 11, [(187, .0), (189, .30), (172, .72), (222, .68), (262, .40), (260, .03)], ((224, 0), (200, 0.71))),
]
SCHENKEL = [
    ('rf', 7, 24, [(4, .02), (24, .12), (28, .45), (15, .82), (-2, .80), (-19, .54), (-27, .32), (-15, .13)], ((8, 0.02), (8, 0.82))),
    ('vl', 7, 30, [(27, .12), (60, .06), (100, .12), (110, .50), (88, .82), (42, .90), (19, .82), (31, .45)], ((70, 0.06), (35, 0.92))),
    ('vm', 8, 20, [(-23, .53), (-5, .80), (-8, .92), (-32, .97), (-62, .90), (-70, .74), (-44, .52)], ((-40, 0.5), (-35, 0.97))),
    ('sar', 3, 8, [(-2, -.02), (8, .0), (-12, .17), (-33, .40), (-72, .72), (-98, .95), (-106, .88), (-78, .62), (-44, .36), (-23, .14)], ((3, -0.02), (-102, 0.92))),
    ('adduktoren', 6, 28, [(-26, .14), (-47, .36), (-80, .62), (-108, .60), (-136, .36), (-142, .05), (-90, .0), (-36, .02)], ((-90, 0), (-60, 0.62))),
    ('hueftb', 3, 10, [(-34, -.2), (4, -.2), (0, -.03), (-22, .12), (-36, .02)], ((-15, -0.2), (-28, 0.12))),
    ('bf', 7, 24, [(116, .20), (178, .14), (179, .52), (164, .78), (128, .99), (110, .88), (117, .52)], ((150, 0.14), (120, 1.0))),
    ('se', 7, 24, [(181, .14), (222, .16), (248, .50), (262, .84), (248, .99), (206, .80), (181, .52)], ((200, 0.14), (254, 1.0))),
    (None, 5, 14, [(-20, .95), (0, .92), (22, .95), (20, 1.04), (0, 1.08), (-20, 1.04)], None),
]
WADE = [
    ('ti', 4, 10, [(4, .10), (30, .07), (42, .36), (27, .76), (8, .88), (1, .50)], ((17, 0.07), (10, 0.88))),
    (None, 3.5, 9, [(46, .10), (74, .08), (74, .50), (62, .88), (46, .62)], ((60, 0.08), (60, 0.88))),
    ('ga', 7, 20, [(98, .02), (178, -.04), (178, .52), (142, .50), (104, .36), (92, .16)], ((140, -0.04), (165, 0.53))),
    ('ga', 7.5, 22, [(182, -.04), (262, .02), (284, .20), (272, .42), (224, .59), (182, .54)], ((225, -0.04), (215, 0.6))),
    ('so', 4, 14, [(78, .20), (100, .38), (142, .54), (180, .57), (224, .63), (275, .46), (289, .28), (296, .52), (250, .80), (180, .90), (108, .80), (78, .52)], ((180, 0.5), (180, 0.9))),
]


# Wie deutlich sich ein Muskel abzeichnet: wenige klare Linien, der Rest geht weich ineinander über (ohne Eintrag: .4)
DEUTLICH = {'ao': .62, 'au': .3, 'sa': .5, 'dv': .55, 'ds': .5, 'dh': .5, 'lat': .5, 'rota': .3, 'tmj': .22, 'to': .4, 'uruecken': .45, 'obl': .3,
            'ts': .5, 'tl': .45, 'vm': .55, 'vl': .4, 'rf': .4, 'sar': .1, 'adduktoren': .2, 'hueftb': .1, 'ga': .5, 'so': .25, 'ti': .3, 'fs': .3, 'fb': .25, 'gm': .5, 'gd': .3}
OHNE = .8  # Formen ohne Namen: ganze Brust, ganzer Bizeps, Trapez


def wechsel(P):
    """Langsam schwankender Faktor .55 bis 1, damit Furchen nicht überall gleich tief sind"""
    x, y, z = P.T * 1.; s = np.sin(x * 31 + 1.3 * np.sin(y * 23)) + np.sin(y * 37 + 1.7 * np.sin(z * 29 + 1)) + np.sin(z * 33 + 1.1 * np.sin(x * 27 + 2)); return .775 + .075 * s


def runden(U, mal=2):
    """Ecken abschneiden, damit Muskeln keine Kanten haben"""
    U = np.array(U, float)
    for _ in range(mal): V = np.roll(U, -1, 0); U = np.stack([.78 * U + .22 * V, .22 * U + .78 * V], 1).reshape(-1, 2)
    return U


RAND = .008  # so weit wächst ein Muskel über seinen Umriss hinaus, bis er an den Nachbarn stößt
_Z = np.random.default_rng(7).random((256, 256))


def rauschen(u, v):
    """Weiches Zufallsmuster, 0 bis 1"""
    a, b = np.floor(u).astype(int), np.floor(v).astype(int); f, g = u - a, v - b; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); z = lambda i, j: _Z[(a + i) & 255, (b + j) & 255]
    return (z(0, 0) * (1 - f) + z(1, 0) * f) * (1 - g) + (z(0, 1) * (1 - f) + z(1, 1) * f) * g


def faser(X, Y, U, von, nach, k):
    """Faserzeichnung 0 bis 1: Linien laufen zwischen den beiden Seiten des Umrisses und bündeln sich an den Enden"""
    von, nach = np.array(von), np.array(nach); a = nach - von; V = np.roll(U, -1, 0); s = np.sign(a[0] * (U[:, 1] - von[1]) - a[1] * (U[:, 0] - von[0])); s2 = np.roll(s, -1)
    def zu(seite):
        d = np.full(len(X), 1e-12)
        for (ax, ay), (bx, by) in zip(U[(s == seite) & (s2 == seite)], V[(s == seite) & (s2 == seite)]):
            ex, ey = bx - ax, by - ay; q = np.clip(((X - ax) * ex + (Y - ay) * ey) / (ex * ex + ey * ey + 1e-15), 0, 1); d += np.hypot(ex, ey) / (np.hypot(X - ax - q * ex, Y - ay - q * ey) + 5e-4) ** 4
        return d ** (-1 / 3)  # weiches Minimum, damit Fasern keine Knicke haben
    l, m = zu(1), zu(-1); quer = np.array([-a[1], a[0]]) / np.hypot(*a); breite = np.ptp(U @ quer) / .0021; q = l / (l + m + 1e-9) * breite; laenge = ((X - von[0]) * a[0] + (Y - von[1]) * a[1]) / np.hypot(*a)
    q = q + 1.0 * rauschen(laenge * 14 + k * 7, q * .08 + 3)
    return .5 * rauschen(q, laenge * 16 + k * 13) + .25 * rauschen(q * 2.1 + 40, laenge * 26 + k * 5) + .25 * rauschen(q * .3 + 9, laenge * 9 + k * 3)


def abstand(X, Y, U, wo):
    """Abstand zum Umriss, innen positiv. Weiter als RAND außerhalb und wo nicht gefragt: -9"""
    lo, hi = U.min(0) - RAND, U.max(0) + RAND; wo = np.flatnonzero(wo & (X > lo[0]) & (X < hi[0]) & (Y > lo[1]) & (Y < hi[1])); aus = np.full(len(X), -9.); aus[wo] = _abstand(X[wo], Y[wo], U); return aus


def _abstand(X, Y, U):
    d = np.full(len(X), 9.); innen = np.zeros(len(X), bool)
    for (ax, ay), (bx, by) in zip(U, np.roll(U, -1, 0)):
        ex, ey = bx - ax, by - ay; t = np.clip(((X - ax) * ex + (Y - ay) * ey) / (ex * ex + ey * ey), 0, 1)
        d = np.minimum(d, np.hypot(X - ax - t * ex, Y - ay - t * ey))
        with np.errstate(divide='ignore', invalid='ignore'): innen ^= ((ay > Y) != (by > Y)) & (X < ex * (Y - ay) / ey + ax)
    return np.where(innen, d, -d)


def felder(P, N, arm, unterarm, G, zeichnen=False):
    """P, N: Punkte und Normalen (rechte Seite nach links gespiegelt). arm, unterarm: Anteil der Knochengewichte. Ergibt Muskelnummer (255 = keiner) und Höhe in m"""
    einh = lambda a: a / (np.linalg.norm(a) + 1e-12); x, y, z = P.T; n = len(P); nr = np.full(n, 255, np.uint8); best = np.full(n, -RAND * .6); h = np.zeros(n); tiefe = np.full(n, -RAND); zweite = np.full(n, -RAND); fas = np.full(n, .5); zaehler = [0]

    def um(a, b, vorn):
        L = np.linalg.norm(b - a); d = (b - a) / L; f = einh(vorn - d * (vorn @ d)); s = np.cross(f, d); s = s if s[0] > 0 else -s
        r = P - a; return (r @ d) / L, np.degrees(np.arctan2(r @ s, r @ f)), L

    def lege(liste, X, Y, sx, sy, gebiet, dreh, h):
        nonlocal best
        for m, hoch, breit, U, *achse in liste:
            U = runden(U) * [sx, sy]; g = gebiet > 0; d = np.maximum(abstand(X * sx, Y * sy, U, g), abstand((X + 360) * sx, Y * sy, U, g)) if dreh else abstand(X, Y, U, g)
            d = np.minimum(d, gebiet); k = np.clip(d / (breit * 1.5e-3), 0, 1); h = np.maximum(h, hoch * 1e-3 * (1.6 * DEUTLICH.get(m, .4) if m else OHNE) * np.sin(k * np.pi / 2) ** 1.1)
            if zeichnen and hoch and achse and achse[0]:
                zweite[:] = np.where(d > tiefe, tiefe, np.maximum(zweite, d)); w = np.flatnonzero(d > tiefe); tiefe[w] = d[w]; zaehler[0] += 1
                if len(w):
                    q = abstand(X[w] * sx, Y[w] * sy, U, np.ones(len(w), bool)) < abstand((X[w] + 360) * sx, Y[w] * sy, U, np.ones(len(w), bool)) if dreh else np.zeros(len(w), bool); fas[w] = faser((X[w] + 360 * q) * sx, Y[w] * sy, U, *[(p[0] * sx, p[1] * sy) for p in achse[0]], zaehler[0])
            if m: w = d > best; nr[w] = MUSKELN.index(m); best = np.maximum(best, d)
        return h

    vorn = N[:, 2] > 0
    linie = np.where(vorn, np.interp(y, [.50, .535, .60, .64, .68], [.236, .228, .188, .165, .150]), np.interp(y, [.50, .52, .55, .592, .64, .68], [.232, .225, .19, .134, .215, .235]))
    aussen = np.where(y >= .50, x - linie, (arm - .5) * .2); weit = lambda b: np.where(b, 9., -9.)
    # Vorn und hinten gehen an der Flanke weich ineinander über
    lege(VORN, x, y, 1, 1, np.minimum(-aussen, weit(vorn & (y > .03))), False, h); lege(HINTEN, x, y, 1, 1, np.minimum(-aussen, weit(~vorn & (y > .03))), False, h)
    merk = zeichnen; zeichnen = False; farbe = nr.copy(), best.copy(); rand = np.minimum(-aussen, weit(y > .03)); hv = lege(VORN, x, y, 1, 1, rand, False, h.copy()); hh = lege(HINTEN, x, y, 1, 1, rand, False, h.copy()); nr[:], best = farbe; zeichnen = merk
    u = np.clip(N[:, 2] / .5 + .5, 0, 1); u = u * u * (3 - 2 * u); h = (hv * u + hh * (1 - u)) * np.clip((.735 - y) / .06, 0, 1)
    a, b, c = G('upperarm01'), G('lowerarm01'), G('wrist'); t, w, L = um(a, b, c - b); h = lege(OBERARM, w, t, .00095, L, np.minimum(aussen, (.5 - unterarm) * .1), True, h)
    quer = G('finger5-1') - G('finger2-1'); hand = G('finger3-1') - c; innen = np.cross(quer, hand); innen = innen if innen[1] < 0 else -innen
    t, w, L = um(b, c, innen); dd = einh(c - b); f = einh(innen - dd * (innen @ dd)); s = np.cross(f, dd); s = s if s[0] > 0 else -s; w = w * np.sign(s @ -quer)  # + = Daumenseite
    h = lege(UNTERARM, w, t, .00072, L, np.minimum(aussen, (unterarm - .5) * .1), True, h)
    leiste = np.clip(N[:, 2] / .5 + .5, 0, 1); bein = np.where(arm < .5, leiste * (.042 + 1.3 * x - y) / 1.64 + (1 - leiste) * (.16 - y), -9.);  # Beine beginnen vorn an der Leiste
    v = np.array([0, 0, 1.]); a, b, c = G('upperleg01'), G('lowerleg01'), G('foot')
    t, w, L = um(a, b, v); h = lege(SCHENKEL, w, t, .0014, L, np.minimum(bein, weit(t < 1.1)), True, h)
    t, w, L = um(b, c, v); h = lege(WADE, w, t, .0009, L, np.minimum(bein, weit(t > -.06)), True, h)
    nr[y > .74] = 255
    return (nr, h * wechsel(P), tiefe, zweite, fas) if zeichnen else (nr, h * wechsel(P))
