"""Werkzeuge für Netze: Verdeckung und Schatten berechnen, Dreiecke verringern"""
import heapq
import numba as nb
import numpy as np
from anatomie import _baum, _strahl, einh


def sichtbar(P, F, sperre, n=90, weite=.6, tief=.05):
    """Dreiecke, die man von außen sehen kann: von jedem aus in viele Richtungen schauen. sperre: Netz, das zusätzlich verdeckt. Dazu, wie frei jeder Punkt liegt (0 bis 1)"""
    V = np.concatenate([P, sperre[0]]); T = np.concatenate([F, sperre[1] + len(P)]); X = V[T]; idx = np.arange(len(T)); baum = _baum(X.min(1), X.max(1), X.mean(1), idx); ja = np.ones(len(T), bool)
    nn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); vn = np.zeros_like(P)
    for a in range(3): np.add.at(vn, F[:, a], nn)
    vn = einh(vn); i = np.arange(n) + .5; f = np.arccos(1 - 2 * i / n); t = np.pi * (1 + 5 ** .5) * i; R = np.stack([np.cos(t) * np.sin(f), np.sin(t) * np.sin(f), np.cos(f)], 1); offen = np.zeros(len(P)); summe = np.zeros(len(P)); fern = np.zeros(len(P))
    for r in R:
        c = vn @ r; q = np.flatnonzero(c > .05); D = np.repeat(r[None], len(q), 0); t_, w = _strahl(P[q] + vn[q] * 4e-4, D, V, T, ja, *baum, idx, weite); frei = ~np.isfinite(t_); nah = np.where(frei, 1, np.clip(t_ / tief, 0, 1)); offen[q] += c[q] * nah; summe[q] += c[q]; fern[q] += frei
    return fern, offen / np.maximum(summe, 1e-9), vn


@nb.njit(cache=True)
def verringern(P, N, F, ziel, streng=4e-6):
    """Weniger Dreiecke: billigste Kanten nacheinander zusammenziehen (Quadrikmaß). Punkte bleiben an ihrer Stelle, damit Normale und Gewichte gültig bleiben"""
    n, m = len(P), len(F); F = F.copy(); Q = np.zeros((n, 10)); lebt = np.ones(m, np.bool_); da = np.ones(n, np.bool_); ver = np.zeros(n, np.int64); kopf = np.full(n, -1, np.int64); ende = np.full(n, -1, np.int64); nx = np.full(3 * m, -1, np.int64)
    for f in range(m):
        a, b, c = P[F[f, 0]], P[F[f, 1]], P[F[f, 2]]; k = np.cross(b - a, c - a); l = np.sqrt((k * k).sum()) + 1e-18; k = k / l; d = -(k * a).sum(); q = np.array([k[0] * k[0], k[0] * k[1], k[0] * k[2], k[0] * d, k[1] * k[1], k[1] * k[2], k[1] * d, k[2] * k[2], k[2] * d, d * d])
        for e in range(3):
            v = F[f, e]; Q[v] += q * l; i = 3 * f + e
            if kopf[v] < 0: kopf[v] = i
            else: nx[ende[v]] = i
            ende[v] = i
    def kosten(v, u):
        q = Q[v] + Q[u]; x, y, z = P[u]; e = q[0] * x * x + 2 * q[1] * x * y + 2 * q[2] * x * z + 2 * q[3] * x + q[4] * y * y + 2 * q[5] * y * z + 2 * q[6] * y + q[7] * z * z + 2 * q[8] * z + q[9]
        d = P[u] - P[v]; l2 = (d * d).sum(); return max(e, 0.) + streng * l2 * (1.02 - (N[u] * N[v]).sum()) + 1e-3 * l2 * l2
    def nachbarn(v):
        s = []; i = kopf[v]
        while i >= 0:
            f = i // 3
            if lebt[f]:
                for e in range(3):
                    if F[f, e] != v: s.append(F[f, e])
            i = nx[i]
        return s
    rand = np.zeros(n, np.bool_)
    for v in range(n):
        s = nachbarn(v)
        for x in s:
            if s.count(x) == 1: rand[v] = True
    H = [(0., 0, 0, 0, 0)]; H.pop()
    for v in range(n):
        for u in nachbarn(v):
            if v < u:
                a, b = (kosten(v, u) if not rand[v] or rand[u] else 1e9), (kosten(u, v) if not rand[u] or rand[v] else 1e9)
                if a <= b: H.append((a, v, u, 0, 0))
                else: H.append((b, u, v, 0, 0))
    heapq.heapify(H); z = m
    while z > ziel and len(H):
        c, v, u, s, w = heapq.heappop(H)
        if c > 1e8: break
        if not da[v] or not da[u] or ver[v] != s or ver[u] != w: continue
        A, B = set(nachbarn(v)), set(nachbarn(u)); gemein = 0
        for x in A:
            if x in B: gemein += 1
        if gemein > 2 or gemein == 0: continue
        gut = True; i = kopf[v]; weg = 0
        while i >= 0:
            f = i // 3
            if lebt[f]:
                a, b, c_ = F[f, 0], F[f, 1], F[f, 2]
                if a == u or b == u or c_ == u: weg += 1
                else:
                    k0 = np.cross(P[b] - P[a], P[c_] - P[a]); a, b, c_ = (u if a == v else a), (u if b == v else b), (u if c_ == v else c_); k1 = np.cross(P[b] - P[a], P[c_] - P[a])
                    if (k0 * k1).sum() < .25 * np.sqrt((k0 * k0).sum() * (k1 * k1).sum()) or (k1 * k1).sum() < 1e-20: gut = False; break
                    nn = N[a] + N[b] + N[c_]  # nicht Schritt für Schritt umklappen: auch gegen die echte Haut prüfen
                    if (k1 * nn).sum() < .25 * np.sqrt((k1 * k1).sum() * (nn * nn).sum()): gut = False; break
            i = nx[i]
        if not gut: continue
        i = kopf[v]
        while i >= 0:
            f = i // 3
            if lebt[f]:
                if F[f, 0] == u or F[f, 1] == u or F[f, 2] == u: lebt[f] = False; z -= 1
                else:
                    for e in range(3):
                        if F[f, e] == v: F[f, e] = u
            i = nx[i]
        nx[ende[u]] = kopf[v]; ende[u] = ende[v]; da[v] = False; Q[u] += Q[v]; ver[u] += 1
        for x in set(nachbarn(u)):
            a, b = (kosten(u, x) if not rand[u] or rand[x] else 1e9), (kosten(x, u) if not rand[x] or rand[u] else 1e9)
            if a <= b: heapq.heappush(H, (a, u, x, ver[u], ver[x]))
            else: heapq.heappush(H, (b, x, u, ver[x], ver[u]))
    return F[lebt]
