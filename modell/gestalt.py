"""Form der Figur: wie kräftig sie ist und wo eine Hautschicht die Muskeln überdeckt"""
import numpy as np
from kraeftig import glocke, kraeftig

STAERKE = .68  # wie viel von den Zunahmen in kraeftig.py


def gestalt(P): return kraeftig(P, STAERKE)


def weichheit(P):
    """Wo eine Hautschicht die Muskelstränge überdeckt: 1 = Brust und Bauch, sonst weniger. 0 an Kopf, Händen und Füßen kommt vom Aufrufer"""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; vorn = glocke((z - .01) / .05) * glocke((.17 - x) / .03) * glocke((1.43 - y) / .05) * glocke((y - .93) / .06); return np.maximum(vorn, .30)
