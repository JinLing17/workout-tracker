"""Reads a binary FBX file: meshes with name and position in space"""
import struct, sys, zlib, numpy as np
def lesen(pfad):
    d = open(pfad, 'rb').read(); ver = struct.unpack_from('<I', d, 23)[0]; g = ver >= 7500; kopf = ('<QQQB', 25) if g else ('<IIIB', 13)
    def wert(p):
        t = chr(d[p]); p += 1
        if t in 'CB': return d[p], p + 1
        if t in 'YIFDL': f = {'Y': 'h', 'I': 'i', 'F': 'f', 'D': 'd', 'L': 'q'}[t]; return struct.unpack_from('<' + f, d, p)[0], p + struct.calcsize(f)
        if t in 'SR': n = struct.unpack_from('<I', d, p)[0]; return d[p + 4:p + 4 + n], p + 4 + n
        n, enc, cl = struct.unpack_from('<III', d, p); p += 12; ty = {'f': '<f4', 'd': '<f8', 'i': '<i4', 'l': '<i8', 'b': 'u1'}[t]; m = cl if enc else n * np.dtype(ty).itemsize; r = d[p:p + m]
        return np.frombuffer(zlib.decompress(r) if enc else r, ty), p + m
    def knoten(p):
        ende, n, _, l = struct.unpack_from(kopf[0], d, p)
        if ende == 0: return None, p + kopf[1]
        p += kopf[1]; name = d[p:p + l].decode(); p += l; w = []; k = []
        for _ in range(n): x, p = wert(p); w.append(x)
        while p < ende:
            c, p = knoten(p)
            if c: k.append(c)
        return (name, w, k), ende
    p = 27; aus = []
    while p < len(d) - 200:
        k, p = knoten(p)
        if k is None: break
        aus.append(k)
    return ver, aus
def netze(pfad):
    ver, w = lesen(pfad); T = {k[0]: k for k in w}; geo, mod = {}, {}
    fin = lambda k, n: next((c for c in k[2] if c[0] == n), None)
    for k in T['Objects'][2]:
        if k[0] == 'Geometry' and fin(k, 'Vertices'): geo[k[1][0]] = (fin(k, 'Vertices')[1][0].reshape(-1, 3), fin(k, 'PolygonVertexIndex')[1][0])
        if k[0] == 'Model':
            e = {c[1][0].decode(): c[1][4:] for c in fin(k, 'Properties70')[2]}; mod[k[1][0]] = (k[1][1].split(b'\0')[0].decode('utf-8', 'replace'), e)
    elt, gm = {}, []
    for c in T['Connections'][2]:
        a, b = c[1][1:3]
        if a in geo and b in mod: gm.append((a, b))
        elif a in mod and b in mod: elt[a] = b
    def lok(e):
        v = lambda n, s: np.array(e.get(n, s), float); M = np.eye(4)
        def rot(w):
            x, y, z = np.radians(w); cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
            return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        M[:3, :3] = rot(v('PreRotation', [0, 0, 0])) @ rot(v('Lcl Rotation', [0, 0, 0])) * v('Lcl Scaling', [1, 1, 1]); M[:3, 3] = v('Lcl Translation', [0, 0, 0]); return M
    def welt(i):
        M = lok(mod[i][1])
        while i in elt: i = elt[i]; M = lok(mod[i][1]) @ M
        return M
    aus = []
    for a, b in gm: V, F = geo[a]; M = welt(b); aus.append((mod[b][0], mod[elt[b]][0] if b in elt else '', V @ M[:3, :3].T + M[:3, 3], F))
    return ver, aus
if __name__ == '__main__':
    ver, N = netze(sys.argv[1]); print('Version', ver, 'Netze', len(N), 'Punkte', sum(len(n[2]) for n in N))
    A = np.concatenate([n[2] for n in N]); print('Raum', A.min(0).round(3), A.max(0).round(3))
    for s in sys.argv[2:]:
        for n in N:
            if s in n[0].lower(): print(f'{n[0][:52]:52} <{n[1][:26]:26} {len(n[2]):6}', n[2].min(0).round(2), n[2].max(0).round(2))
    open(sys.argv[1] + '.namen.txt', 'w', encoding='utf-8').write('\n'.join(f'{n[0]}\t{n[1]}\t{len(n[2])}' for n in N))
