"""Form der beiden Figuren aus demselben Anatomiemodell. FIGUR=frau als Umgebungsvariable baut die Frau, sonst den Mann.
Gelenkhöhen bleiben gleich, damit jede Stellung in posen.js für beide passt"""
import os
import numpy as np
from kraeftig import GLIEDER, glocke, kraeftig, verlauf

FRAU = os.environ.get('FIGUR') == 'frau'
STAERKE = .10 if FRAU else .68  # wie viel von den Zunahmen in kraeftig.py
# Gliedmaßen der Frau: schlanker entlang derselben Achsen
SCHLANK = [[(-.25, 0), (0, -.10), (.35, -.17), (.65, -.17), (1., -.10), (1.2, 0)], [(-.15, -.0), (.05, -.10), (.3, -.13), (.7, -.12), (1., -.08)],
           [(-.10, 0), (.10, .03), (.40, .02), (.75, -.04), (.95, -.06), (1.1, 0)], [(-.05, 0), (.12, -.07), (.35, -.10), (.7, -.10), (1., -.05)]]
HOEHE, BREITE = [0, .45, .62, .80, .88, .96, 1.08, 1.20, 1.32, 1.40, 1.46, 1.52, 1.57], [.97, .97, 1.0, 1.055, 1.10, 1.06, .865, .865, .875, .875, .895, .95, 1.]


def weiblich(P):
    Q = kraeftig(P, STAERKE); s = np.where(Q[:, :1] < 0, -1., 1.); Q[:, 0] = np.abs(Q[:, 0]); D = np.zeros_like(Q)
    for (a, b, R, _), st in zip(GLIEDER, SCHLANK):
        a, b = (kraeftig(np.array([q], float), STAERKE)[0] for q in (a, b)); d = b - a; t = (Q - a) @ d / (d @ d); r = Q - a - np.outer(t, d); D += r * (verlauf(t, st) * np.exp(-((r ** 2).sum(1) / R ** 2) ** 1.5))[:, None]
    Q = Q + D; x, y, z = Q.T.copy()
    # Rumpf je Höhe schmaler oder breiter, der Arm rückt als Ganzes mit
    innen = np.interp(y, [.70, 1.06, 1.25, 1.33, 1.42], [.190, .160, .148, .135, .120]); arm = glocke((x - innen) / np.interp(y, [1.22, 1.34], [.03, .09]) + .5) * glocke((1.50 - y) / .05) * glocke((y - .62) / .06 + (x - .19) / .03); f = np.interp(y, HOEHE, BREITE)
    for _ in range(2): f = (np.interp(y - .03, HOEHE, BREITE) + 2 * f + np.interp(y + .03, HOEHE, BREITE)) / 4
    Q[:, 0] = x * f * (1 - arm) + (x - .0225) * arm
    rumpf = 1 - arm; Q[:, 2] = z - .07 * rumpf * (z + .02) * np.exp(-((y - 1.10) / .13) ** 2) - .04 * rumpf * (z + .02) * np.exp(-((y - 1.35) / .10) ** 2)
    glut = np.exp(-((x - .085) / .075) ** 2 - ((y - .885) / .085) ** 2) * glocke(-(z + .02) / .06); Q[:, 2] -= .012 * glut
    # Brust: glatte Wölbung, unten kürzer als oben
    h = np.where(y > 1.258, .078, .044); b = np.exp(-(np.abs((x - .076) / .060) ** 2.4) - np.abs((y - 1.258) / h) ** 2.2) * glocke((z - .02) / .05) * (1 - arm); Q[:, 2] += .042 * b; Q[:, 1] -= .006 * b
    # Hals schlanker, Hände und Füße kleiner
    n = np.exp(-((y - 1.475) / .045) ** 2) * glocke((.085 - x) / .03); Q[:, 0] *= 1 - .09 * n; Q[:, 2] = Q[:, 2] - (Q[:, 2] + .022) * .07 * n
    hand = np.array([.262 - .0225, .845, .035]); g = glocke((.875 - y) / .05) * glocke((x - .19) / .02) * (y > .6); Q += (hand - Q) * (.09 * g)[:, None]
    fuss = glocke((.11 - y) / .06); Q[:, 0] -= (Q[:, 0] - .080) * .07 * fuss; Q[:, 2] -= (Q[:, 2] + .02) * .05 * fuss
    Q[:, 0] *= s[:, 0]; return Q


def gestalt(P): return weiblich(P) if FRAU else kraeftig(P, STAERKE)


def weichheit(P):
    """Wo eine Hautschicht die Muskelstränge überdeckt: 1 = Brust und Bauch, sonst weniger. 0 an Kopf, Händen und Füßen kommt vom Aufrufer"""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; vorn = glocke((z - .01) / .05) * glocke((.17 - x) / .03) * glocke((1.43 - y) / .05) * glocke((y - .93) / .06); return np.maximum(vorn, .75 if FRAU else .30)
