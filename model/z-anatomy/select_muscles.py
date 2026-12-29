"""Selects the visible muscles of the left side from MuscularSystem100.fbx (Z-Anatomy, CC BY-SA 4.0): python select_muscles.py <fbx> -> muscles.npz
Abbreviations as in anatomy.py, '-' = without a color of its own, '=' = tendon.
In the source the ascending and descending part of the trapezius are swapped (the "ascending" one is at the neck), so they are assigned by position here"""
import sys
from pathlib import Path
import numpy as np
from fbx import netze

WAHL = {'Clavicular head of pectoralis': 'bo', 'Sternocostal head of pectoralis': 'bm', '(Abdominal part of pectoralis': 'bu', 'Clavicular part of deltoid': 'dv', 'Acromial part of deltoid': 'ds', 'Scapular spinal part of deltoid': 'dh',
        'Infraspinatus': 'rota', 'Teres minor': 'rota', 'Supraspinatus': 'rota', 'Teres major': 'tmj', 'Ascending part of trapezius': 'to', 'Transverse part of trapezius': 'tm', 'Descending part of trapezius': 'tu', 'Latissimus dorsi': 'lat', 'Rhomboid major': 'tm',
        'Long head of biceps brachii': 'bl', 'Short head of biceps brachii': 'bk', 'Brachialis': 'bra', 'Coracobrachialis': '-', 'Long head of triceps': 'tl', 'Lateral head of triceps': 'ts', 'Medial head of triceps': 'td', 'Brachioradialis': 'brr',
        'Superficial head of pronator': 'fb', 'Humeral head of flexor carpi ulnaris': 'fb', 'Ulnar head of flexor carpi ulnaris': 'fb', 'Humero-ulnar head of flexor': 'fb', 'Radial head of flexor': 'fb', 'Flexor carpi radialis': 'fb', 'Palmaris longus': 'fb', 'Flexor digitorum profundus': 'fb', 'Flexor pollicis longus': 'fb',
        'Extensor digitorum': 'fs', 'Ulnar head of extensor': 'fs', 'Humeral head of extensor': 'fs', 'Extensor carpi radialis': 'fs', 'Anconeus': 'fs', 'Extensor digiti minimi': 'fs', 'Abductor pollicis longus': 'fs', 'Extensor pollicis': 'fs', 'Extensor indicis': 'fs', 'Supinator': 'fs',
        'Rectus abdominis': 'ao', 'External abdominal oblique': 'obl', 'Serratus anterior': 'sa', 'Pectoralis minor': '-', 'Longissimus thoracis': 'uruecken', 'Iliocostalis': 'uruecken', 'Spinalis thoracis': 'uruecken', 'Serratus posterior inferior': '-',
        'Iliacus': 'hueftb', 'Psoas': 'hueftb', 'Rectus femoris': 'rf', 'Vastus lateralis': 'vl', 'Vastus medialis': 'vm', 'Vastus intermedius': 'vl', 'Sartorius': 'sar', 'Adductor magnus': 'adduktoren', 'Adductor longus': 'adduktoren', 'Adductor brevis': 'adduktoren', 'Pectineus': 'adduktoren', 'Gracilis': 'adduktoren',
        'Gluteus maximus muscle': 'gm', 'Gluteus medius muscle': 'gd', 'Tensor fasciae latae': 'gd', 'Iliotibial tract': '=', 'Long head of biceps femoris': 'bf', 'Short head of biceps femoris': 'bf', 'Semimembranosus': 'se', 'Semitendinosus': 'se',
        'Lateral head of gastrocnemius': 'ga', 'Medial head of gastrocnemius': 'ga', 'Soleus': 'so', 'Calcaneal tendon': '=', 'Plantaris': '-', 'Popliteus': '-', 'Tibialis anterior': 'ti', 'Extensor digitorum longus': 'ti', 'Extensor hallucis longus': 'ti', 'Fibularis': '-', 'Flexor digitorum longus': '-', 'Flexor hallucis longus': '-', 'Tibialis posterior': '-',
        'Sternocleidomastoid': '-', 'Splenius': '-', 'Levator scapulae': '-', 'Scalenus': '-', 'Omohyoid': '-', 'Sternohyoid': '-', 'Sternothyroid': '-', 'Semispinalis': '-'}


def dreiecke(F):
    e = np.flatnonzero(F < 0); s = np.r_[0, e[:-1] + 1]; n = e - s + 1; G = np.where(F < 0, ~F, F); T = []
    for k in np.unique(n):
        w = s[n == k]
        for j in range(1, k - 1): T.append(np.stack([G[w], G[w + j], G[w + j + 1]], 1))
    return np.concatenate(T)


if __name__ == '__main__':
    P, F, I, K, namen, o = [], [], [], [], [], 0
    for name, _, V, f in netze(sys.argv[1])[1]:
        k = next((WAHL[a] for a in sorted(WAHL, key=len, reverse=True) if name.startswith(a)), None)  # the longest matching name applies
        if k is None or not name.endswith('.l') or 'bursa' in name.lower() or 'sheath' in name.lower() or 'brevis of foot' in name.lower() or name.startswith('Extensor digitorum brevis'): continue
        t = dreiecke(f); P.append(V / 100); F.append(t + o); I.append(np.full(len(t), len(K))); K.append(k); namen.append(name[:-2]); o += len(V)
    fehlt = [a for a in WAHL if not any(n.startswith(a) for n in namen)]; print(len(K), 'Muskeln', o, 'Punkte, nicht gefunden:', fehlt)
    np.savez_compressed(Path(__file__).parent / 'muscles.npz', P=np.concatenate(P).astype('f4'), F=np.concatenate(F).astype('i4'), I=np.concatenate(I).astype('u1'), kuerzel=np.array(K), namen=np.array(namen))
