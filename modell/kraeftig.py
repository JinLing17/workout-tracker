"""Macht das Anatomiemodell muskulöser. Nicht einzelne Muskeln, sondern der Raum um sie wird weich aufgeblasen: Nachbarn wachsen gemeinsam, nichts reißt oder schneidet sich"""
import numpy as np
from scipy.interpolate import PchipInterpolator

glocke = lambda q: np.clip(q, 0, 1) ** 2 * (3 - 2 * np.clip(q, 0, 1))
# Glieder: Achse von a nach b, Reichweite quer dazu, Zunahme entlang der Achse (Stelle 0 bis 1, Stärke)
GLIEDER = [
    ((.178, 1.378, -.030), (.217, 1.118, -.040), .085, [(-.25, .0), (.0, .28), (.35, .66), (.65, .66), (1., .20), (1.2, 0)]),  # Oberarm
    ((.217, 1.118, -.040), (.268, .845, .035), .070, [(-.15, .0), (.05, .26), (.30, .46), (.60, .20), (.9, .0)]),  # Unterarm
    ((.092, .905, -.015), (.084, .455, -.018), .130, [(-.10, .0), (.10, .08), (.40, .18), (.70, .18), (.93, .03), (1., 0)]),  # Oberschenkel
    ((.084, .455, -.030), (.074, .075, -.052), .085, [(.0, .0), (.12, .10), (.30, .34), (.50, .20), (.75, .0)]),  # Unterschenkel
]
SCHMAL = .08
# Kuppen: Mitte, Reichweite je Achse, Verschiebung nach außen
KUPPEN = [
    ((.095, 1.300, .090), (.095, .075, .10), (.008, .0, .034)),  # Brust
    ((.200, 1.360, -.025), (.060, .070, .075), (.010, .008, .0)),  # Schulter
    ((.150, 1.240, -.070), (.080, .110, .09), (.028, .0, -.014)),  # Latissimus
    ((.070, 1.440, -.060), (.070, .055, .07), (.0, .026, -.010)),  # Trapez oben
    ((.075, 1.330, -.110), (.080, .110, .07), (.0, .0, -.016)),  # oberer Rücken
    ((.085, .880, -.110), (.090, .090, .08), (.0, .0, -.010)),  # Gesäß
]


def verlauf(t, st):
    """Weiche Kurve durch die Stützstellen: mit geraden Stücken entstehen Knicke, die als Bänder quer über Arm und Bein zu sehen sind"""
    x, y = np.array(st, float).T; return PchipInterpolator(np.r_[x[0] - .2, x[0] - .1, x, x[-1] + .1, x[-1] + .2], np.r_[0, 0, y, 0, 0])(np.clip(t, x[0] - .2, x[-1] + .2))


def kraeftig(P, staerke=1.):
    """P: Punkte des Anatomiemodells, beide Seiten"""
    s = np.where(P[:, :1] < 0, -1., 1.); Q = P * np.concatenate([s, np.ones((len(P), 2))], 1); D = np.zeros_like(Q)
    for a, b, R, st in GLIEDER:
        a, b = np.array(a), np.array(b); d = b - a; t = (Q - a) @ d / (d @ d); r = Q - a - np.outer(t, d); D += r * (verlauf(t, st) * np.exp(-((r ** 2).sum(1) / R ** 2) ** 1.5))[:, None]
    mitte = glocke(Q[:, 0] / .03)  # an der Körpermitte nichts zur Seite schieben
    for c, w, v in KUPPEN: e = np.exp(-(((Q - np.array(c)) / np.array(w)) ** 2).sum(1)); D += e[:, None] * np.array(v) * np.stack([mitte, np.ones_like(mitte), np.ones_like(mitte)], 1)
    # Breitere Schultern: Arm samt Hand als Ganzes nach außen, Taille etwas breiter
    y = Q[:, 1]; innen = np.interp(y, [1.06, 1.32], [.158, .045]); D[:, 0] += .004 * glocke((Q[:, 0] - innen) / np.interp(y, [1.06, 1.32], [.030, .14])) * glocke((y - .66) / .06 + (Q[:, 0] - .19) / .03) * glocke((1.56 - y) / .08); D[:, 0] += .11 * Q[:, 0] * np.exp(-((y - 1.06) / .10) ** 2) * (1 - glocke((Q[:, 0] - .16) / .03))
    # Insgesamt schmaler, der Kopf behält seine Breite
    Q = Q + D * staerke; Q[:, 0] *= 1 - SCHMAL * glocke((1.46 - y) / .09); Q[:, 0] *= s[:, 0]; return Q
