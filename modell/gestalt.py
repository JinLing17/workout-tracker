"""Shape of the figure: how strong it is and where a skin layer covers the muscles"""
import numpy as np
from kraeftig import glocke, kraeftig

STAERKE = .68  # how much of the increases in kraeftig.py


def gestalt(P): return kraeftig(P, STAERKE)


def weichheit(P):
    """Where a skin layer covers the muscle strands: 1 = chest and belly, less elsewhere. 0 on head, hands and feet comes from the caller"""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; vorn = glocke((z - .01) / .05) * glocke((.17 - x) / .03) * glocke((1.43 - y) / .05) * glocke((y - .93) / .06); return np.maximum(vorn, .30)
