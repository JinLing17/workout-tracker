"""Zeichnet das Symbol der Web-App (Hantel) nach app/web-symbole/. Aufruf: python app/scripts/symbole.py"""
from pathlib import Path
from PIL import Image, ImageDraw

ZIEL = Path(__file__).resolve().parent.parent / 'web-symbole'
ZIEL.mkdir(exist_ok=True)
G = 1024
bild = Image.new('RGB', (G, G), '#0b666d')
d = ImageDraw.Draw(bild)
# Stange, große und kleine Scheiben: alles in den mittleren 64 %, damit runde Masken nichts abschneiden
for x0, y0, x1, y1 in [(190, 482, 834, 542), (300, 322, 382, 702), (642, 322, 724, 702), (226, 392, 284, 632), (740, 392, 798, 632)]:
    d.rounded_rectangle((x0, y0, x1, y1), radius=26, fill='#ffffff')
for n in (180, 192, 512):
    bild.resize((n, n), Image.LANCZOS).save(ZIEL / f'symbol-{n}.png', optimize=True)
