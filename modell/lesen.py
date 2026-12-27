"""Liest das MakeHuman-Modell (CC0) und fasst das Skelett auf die Knochen zusammen, die die App bewegt."""
import json, re
import numpy as np
from pathlib import Path

Q = Path(__file__).parent / 'makehuman'
MITTE = ['becken', 'bauch', 'brust', 'hals', 'kopf']
SEITE = ['schulter', 'oa1', 'oa2', 'ua1', 'ua2', 'hand', 'os1', 'os2', 'us1', 'us2', 'fuss', 'zehen']
KNOCHEN = MITTE + [k + s for s in 'LR' for k in SEITE]


def ziel(name):
    """Zuordnung MakeHuman-Knochen -> App-Knochen"""
    s = name[-1] if name[-2:] in ('.L', '.R') else ''
    n = name[:-2] if s else name
    if n in ('root', 'pelvis'): return 'becken'
    if n in ('spine05', 'spine04'): return 'bauch'
    if n in ('spine03', 'spine02', 'spine01', 'breast'): return 'brust'
    if n.startswith('neck'): return 'hals'
    if n in ('clavicle', 'shoulder01'): return 'schulter' + s
    for a, b in (('upperarm0', 'oa'), ('lowerarm0', 'ua'), ('upperleg0', 'os'), ('lowerleg0', 'us')):
        if n.startswith(a): return b + n[-1] + s
    if n == 'wrist' or n.startswith(('metacarpal', 'finger')): return 'hand' + s
    if n == 'foot': return 'fuss' + s
    if n.startswith('toe'): return 'zehen' + s
    return 'kopf'


def laden():
    v, quads, gruppe = [], [], ''
    for l in open(Q / 'base.obj', encoding='utf-8'):
        if l.startswith('v '): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('g '): gruppe = l[2:].strip()
        elif l.startswith('f ') and gruppe == 'body': quads.append([int(x.split('/')[0]) - 1 for x in l.split()[1:]])
    v = np.array(v)
    for l in open(Q / 'universal-male-young-maxmuscle-averageweight.target', encoding='utf-8'):
        if l.strip() and l[0] != '#':
            i, *d = l.split(); v[int(i)] += [float(x) for x in d]
    v *= .1  # Meter
    skel = json.load(open(Q / 'default.mhskel', encoding='utf-8'))
    gel = {k: v[idx].mean(0) for k, idx in skel['joints'].items()}
    kn = {n: (gel[b['head']], gel[b['tail']], b['parent']) for n, b in skel['bones'].items()}
    gew = json.load(open(Q / 'default_weights.mhw', encoding='utf-8'))['weights']
    return v, quads, kn, gew
