# Muskeln aus Z-Anatomy

`muskeln.npz` ist eine Auswahl der sichtbaren Muskeln der linken Körperseite aus `MuscularSystem100.fbx`
(https://github.com/LluisV/Z-Anatomy, Ordner `Resources/Models/FBX`, 37 MB, nicht im Projekt abgelegt).
Neu erzeugen: `python modell/z-anatomy/auswahl.py <Pfad zur FBX-Datei>`.

`figur.npz` enthält das Rohmaterial der Figur: alle Muskeln der linken Seite ohne Faszien, Schleimbeutel und Sehnenscheiden (mp, mf, mi = Nummer in `muskeln.npz` oder -1),
die Knochen (kp, kf) aus `SkeletalSystem100.fbx` und die Füße (fp, ff) aus `Regions of human body100.fbx`. Von Hand zusammengestellt, dafür gibt es kein fertiges Skript.

Namensnennung (Pflicht):

- BodyParts3D - The Database Center for Life Science - CC-BY-SA 2.1 Japan
- Z-Anatomy - The open source atlas of anatomy - CC-BY-SA 4.0

Weitergabe unter gleichen Bedingungen: Das gilt für `muskeln.npz`, `figur.npz` und alles daraus Erzeugte: `modell/figur-modell.js`, `modell/figur-modell-offen.js`, `prototype/koerper.js`, `prototype/bilder/`.
Der Hinweis steht in der App unter Verlauf > Körper & Daten.
