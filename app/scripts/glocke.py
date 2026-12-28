"""Erzeugt die Glocke am Ende der Pause: zwei kurze Schläge direkt hintereinander wie im Boxring.
Aufruf: python app/scripts/glocke.py   Dieselben Teiltöne stehen in beep() in prototype/index.html."""
import wave
from pathlib import Path
import numpy as np

RATE, GRUND, ABSTAND, DAUER, SPITZE = 44100, 940, .24, 1.7, .50
# Vielfaches des Grundtons, Stärke, Abklingen je Sekunde. Ungerade Verhältnisse klingen nach Metall, das Paar um 1 schwebt leicht
TEILE = [(1, 1, 4.2), (1.006, .5, 4.2), (2.03, .55, 5.5), (2.74, .45, 7), (4.12, .25, 10), (5.43, .14, 15)]

t = np.arange(int(RATE * DAUER)) / RATE
ton = np.zeros_like(t)
for start, staerke in ((0, .85), (ABSTAND, 1)):
    x = np.clip(t - start, 0, None)
    schlag = sum(v * np.exp(-d * x) * np.sin(2 * np.pi * GRUND * f * x) for f, v, d in TEILE)
    # Der Klöppel dämpft beim zweiten Schlag den Rest des ersten
    ton = np.where(t < start, ton, ton * np.exp(-25 * x) + staerke * schlag * np.minimum(1, x / .0015))
ton *= np.minimum(1, (DAUER - t) / .15)
ton *= SPITZE / np.abs(ton).max()
ziel = Path(__file__).parent.parent / 'android/app/src/main/res/raw/rest_bell.wav'
with wave.open(str(ziel), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes((ton * 32767).astype('<i2').tobytes())
