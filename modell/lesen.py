"""Liest das MakeHuman-Modell (CC0) und fasst das Skelett auf die Knochen zusammen, die die App bewegt."""
import json, re
import numpy as np
from pathlib import Path

Q = Path(__file__).parent / 'makehuman'
MITTE = ['becken', 'bauch', 'brust', 'hals', 'kopf']
SEITE = ['schulter', 'oa1', 'oa2', 'ua1', 'ua2', 'hand', 'os1', 'os2', 'us1', 'us2', 'fuss', 'zehen']
KNOCHEN = MITTE + [k + s for s in 'LR' for k in SEITE]

# Statur aus den Formen von MakeHuman: Datei -> Anteil (x- = links und rechts)
FORM = {
    'caucasian-male-young': 1, 'universal-male-young-maxmuscle-minweight': .45, 'universal-male-young-maxmuscle-averageweight': .55,
    'male-young-maxmuscle-minweight-idealproportions': 1,
    'torso-vshape-incr': .55, 'torso-muscle-dorsi-incr': 1, 'torso-muscle-pectoral-incr': 1.2, 'stomach-tone-incr': 1, 'pelvis-tone-incr': .6,
    'x-upperarm-shoulder-muscle-incr': 1.3, 'x-upperarm-muscle-incr': 1.6, 'x-lowerarm-muscle-incr': 1.6, 'x-upperleg-muscle-incr': 1.8, 'x-lowerleg-muscle-incr': 1.4,
}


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


GESICHT = {}  # was die Vorlage am Kopf männlich macht, je Punkt


def laden():
    v, quads, gruppe, vt, uvq, auge, augeuv = [], [], '', [], [], [], []
    for l in open(Q / 'base.obj', encoding='utf-8'):
        if l.startswith('v '): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '): vt.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '): gruppe = l[2:].strip()
        elif l.startswith('f ') and gruppe in ('helper-l-eye', 'helper-r-eye'): auge.append([int(x.split('/')[0]) - 1 for x in l.split()[1:]]); augeuv.append([int(x.split('/')[1]) - 1 for x in l.split()[1:]])
        elif l.startswith('f ') and gruppe == 'body': quads.append([int(x.split('/')[0]) - 1 for x in l.split()[1:]]); uvq.append([int(x.split('/')[1]) - 1 for x in l.split()[1:]])
    v = np.array(v); mann = np.zeros_like(v)
    for name, anteil in FORM.items():
        for datei in ([f'{s}-{name[2:]}' for s in 'lr'] if name.startswith('x-') else [name]):
            for l in open(Q / f'{datei}.target', encoding='utf-8'):
                if l.strip() and l[0] != '#':
                    i, *d = l.split(); d = [anteil * float(x) for x in d]; v[int(i)] += d; mann[int(i)] += d if name == 'caucasian-male-young' else 0
    v *= .1  # Meter
    skel = json.load(open(Q / 'default.mhskel', encoding='utf-8'))
    gel = {k: v[idx].mean(0) for k, idx in skel['joints'].items()}
    kn = {n: (gel[b['head']], gel[b['tail']], b['parent']) for n, b in skel['bones'].items()}
    gew = json.load(open(Q / 'default_weights.mhw', encoding='utf-8'))['weights']
    # Augäpfel gehören bei MakeHuman nicht zum Körper: hinten anhängen
    n = max(max(f) for f in quads) + 1; alt = sorted({i for f in auge for i in f}); neu = {a: n + k for k, a in enumerate(alt)}
    v = np.concatenate([v[:n], v[alt]]); GESICHT['mann'] = .1 * np.concatenate([mann[:n], mann[alt]]); quads += [[neu[i] for i in f] for f in auge]; gew = {k: [(i, w) for i, w in l if i < n] for k, l in gew.items()}; gew['head'] += [(i, 1.) for i in neu.values()]
    return v, quads, kn, gew, np.array(vt), np.array(uvq + augeuv), n
