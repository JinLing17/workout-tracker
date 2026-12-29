# Muscles from Z-Anatomy

`muskeln.npz` is a selection of the visible muscles of the left half of the body from `MuscularSystem100.fbx`
(https://github.com/LluisV/Z-Anatomy, folder `Resources/Models/FBX`, 37 MB, not stored in this project).
Create it again: `python modell/z-anatomy/auswahl.py <path to the FBX file>`.

`figur.npz` holds the raw material of the figure: all muscles of the left side without fasciae, bursae and tendon sheaths (mp, mf, mi = number in `muskeln.npz` or -1),
the bones (kp, kf) from `SkeletalSystem100.fbx` and the feet (fp, ff) from `Regions of human body100.fbx`. Put together by hand, there is no finished script for it.

Attribution (required):

- BodyParts3D - The Database Center for Life Science - CC-BY-SA 2.1 Japan
- Z-Anatomy - The open source atlas of anatomy - CC-BY-SA 4.0

Share alike: this applies to `muskeln.npz`, `figur.npz` and everything made from them: `modell/figur-modell*.js`, `prototype/koerper.js`, `prototype/bilder/`.
The app shows the notice under Settings > About.

`License.txt` is the unchanged license file of Z-Anatomy. It also lists models with non-commercial licenses (inner ear, kidney). They are not used here.
