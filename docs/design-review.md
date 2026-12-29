# Design-Prüfung: Was die Oberfläche besser machen kann

Stand der Prüfung: 29.12.2026, `prototype/index.html` auf `main` (0f7b6f0). **Alle 15 Vorschläge sind seit dem 29.12.2026 umgesetzt**, siehe [Umsetzung](#umsetzung). Befunde und Zahlen unten beschreiben den Stand davor, die Bilder zeigen vorher und jetzt. Bedienung, Datensicherheit und Barrierefreiheit waren Thema der [UX-Prüfung](ux-review.md), hier geht es um Gestaltung.

Grundlage: 13 Studien im Volltext gezielt gelesen, 11 weitere nur als Zusammenfassung, 18 ausgezeichnete Apps angesehen, 30 Ansichten der App hell und dunkel aufgenommen und vermessen.

## Kurzfazit

Das Handwerk stimmt: Alle sichtbaren Texte erfüllen den Mindestkontrast, die Figur ist eigenständig, die Satztabelle ist klar. Was fehlt, ist **Rangordnung**. Fast alles auf einer Seite ist gleich laut, und das Persönliche (deine Woche, dein Rekord) steht unter Verwaltung und Erklärtexten. Die ausgezeichneten Apps machen es umgekehrt: eine Hauptsache je Bildschirm, in Worten gedeutet, der Rest leiser.

| Nr. | Vorschlag | Wirkung | Umfang | Berührt eine Entscheidung? |
|---|---|---|---|---|
| 1 | Trainingsseite beginnt mit deiner Woche statt mit Vorlagen | groß | mittel | ja, Reihenfolge der Trainingsseite |
| 2 | Zusammenfassung: erst der Erfolg, dann die Knöpfe | groß | klein | nein |
| 3 | Rangordnung der Schrift, 7 statt 21 Größen | groß | mittel | nein |
| 4 | Knöpfe zweiter Reihe sichtbar machen | mittel | klein | nein |
| 5 | Dunkles Design: Flächen trennen | mittel | klein | nein |
| 6 | Verlauf: Balken ab null, runde Achse, weniger Umschalter | mittel | mittel | nein |
| 7 | Laufendes Workout: Pausenzeit 3-mal statt 7-mal | mittel | klein | ja, Pause wie bei Strong |
| 8 | Leiste unten mit Symbol und Wort | mittel | klein | nein |
| 9 | Übung: Bilder als Streifen, Rekorde nach oben | mittel | klein | nein, Reihenfolge bleibt |
| 10 | Zu kleine Trefferflächen vergrößern | mittel | klein | nein |
| 11 | Lücken bei den Muskeln zeigen statt aufzählen | mittel | mittel | nein |
| 12 | Erklärtexte nur, solange etwas leer ist | klein | klein | nein |
| 13 | Akzentfarbe nur für das, was reagiert | klein | klein | nein |
| 14 | Ein Raster, drei Radien | klein | mittel | nein |
| 15 | Dunkelrote Balken im dunklen Design | klein | klein | nein, die Farbe bleibt |

Umfang: klein = wenige Zeilen, meist CSS. Mittel = Aufbau einer Ansicht ändern.

Die Bilder unten sind Aufnahmen der App mit Beispieldaten: links der Stand der Prüfung, rechts der umgesetzte.

## Umsetzung

Was jetzt gilt, steht in den [Entscheidungen](entscheidungen.md#gestaltung). Nachgemessen im Browser bei 375 px Breite:

| | vorher | jetzt |
|---|---|---|
| "Letzte 7 Tage" beginnt bei | 776 px | 84 px |
| Länge der Trainingsseite | 5,4 Bildschirme | 2,4 |
| Rekorde in der Übung beginnen bei | 638 px | 351 px |
| Schriftgrößen | 21 | 8 |
| "3:00" im laufenden Workout | 7-mal | 3-mal |

Anders als vorgeschlagen:

- **3:** Eine achte Größe (40 px), nur für den Rekord nach dem Workout.
- **6:** Die grauen Balken sind dunkler als im Entwurf, der hatte auf Weiß nur 2,0 : 1. Jetzt 3,46 hell und 4,06 dunkel. Es bleiben drei Umschalter, der Zeitraum steht aber unter dem Diagramm und sieht anders aus als der Bereich.
- **7:** Kurz darauf ersetzt: Die Restzeit steht jetzt in einer festen Leiste unten statt zwischen den Sätzen und neben der Uhr. Das Bild zeigt noch den Stand davor.
- **9:** Im Streifen saß das vierte Bild höher, wenn seine Beschriftung zwei Zeilen brauchte. Jetzt stehen alle auf einer Höhe, gemessen bei allen Übungen mit Ablaufbildern, als Streifen und groß.
- **10:** Getrennte Felder für links und rechts sind 44 × 48, mehr Breite hat die Tabelle nicht. Bei 320 px Breite sind sie 37 px breit.
- **14:** Innerhalb kleiner Bauteile gibt es weiter Abstände wie 4, 6 und 12 px. Wie viele linke Kanten es im Verlauf jetzt sind, wurde nicht neu gezählt.

## Die Vorschläge

### 1. Trainingsseite beginnt mit deiner Woche

![Trainingsseite vorher und jetzt](design-review/training.jpg)

**Befund.** Zuerst kommen Startknopf, Erklärung, vier Vorlagen, noch eine Erklärung und Pläne. "Letzte 7 Tage" beginnt bei 776 px, sichtbar sind 755 px: Ohne Scrollen steht auf der Startseite nichts über dich. Darunter folgen dieselben großen Karten wie im Verlauf, die Seite ist 5,4 Bildschirme lang.

**Vorschlag.** Eine Hauptkarte mit einem deutenden Satz, sechs Balken je Muskelgruppe, größerer Figur und dem Startknopf. Danach Vorlagen und Pläne als kompakte Liste, "Zuletzt" als kurze Zeilen. Mit aktivem Plan steht dessen nächstes Workout in der Hauptkarte, die Woche darunter.

**Warum.** Über 70 % der Blicke auf einen Fitness-Tracker dauern nur etwa 5 Sekunden [11]. Balken sind in rund einer Viertelsekunde vergleichbar [6]. Darstellungen mit einem hervorgehobenen Punkt wurden besser bewertet als nur aufgeräumte [7]. Gentler Streak deutet den Tag ebenfalls in einem Satz. "Zeit für" statt "Kommt zu kurz", weil Rückmeldungen über Hindernisse als wertender empfunden wurden als solche über Erfolge [13].

**Entscheidung nötig.** Festgelegt sind die letzten zehn Workouts unter dem Startknopf und höchstens vier Vorlagen direkt auf der Seite. Beides kann bleiben, nur Reihenfolge und Größe ändern sich.

### 2. Zusammenfassung: erst der Erfolg

![Zusammenfassung vorher und jetzt](design-review/zusammenfassung.jpg)

**Befund.** "Workout geschafft" ist eine kleine Titelzeile. Zwischen Zahlen und Rekord liegen vier Verwaltungsknöpfe, der Rekord beginnt erst bei 467 px.

**Vorschlag.** Der Rekord wird das größte Element (im Entwurf bei 179 px), dann Zahlen und Figur. Notiz und Vorlage folgen nach der Figur, Wiederholen und Bearbeiten wandern in ein Menü. Ohne Rekord übernimmt der Name mit den drei Zahlen die Hauptrolle. Aus dem Verlauf geöffnet dürfen die Knöpfe oben bleiben, dort will man eher etwas tun.

**Warum.** Duolingo, Any Distance und (Not Boring) Habits machen den Abschluss zum stärksten Moment. Strava zeigt ein Krafttraining als große Körperfigur mit vier Zahlen darunter. Das geht auch ruhig: Gold gibt es bei uns schon, und es steht nur für Rekorde.

### 3. Rangordnung der Schrift

**Befund.**
- Abschnitte ("Zuletzt", 19 px, 600) sind kleiner und leichter als die Kartentitel darunter (20 px, 700). Die Gliederung steht damit auf dem Kopf.
- 21 verschiedene Schriftgrößen, davon viele kaum unterscheidbar: 12 / 12,4 / 12,5 / 13 und 19 / 20 / 21 / 22 / 23 / 24 / 25 / 26.
- Kleine Schrift liegt unter der Lesegrenze. 12,5 px ergeben eine x-Höhe von rund 1,0 mm. Flüssiges Lesen braucht etwa 1,05 mm bei 30 cm und 1,4 mm bei 40 cm Abstand [8] (gerechnet mit 160 px je Zoll). Achsen im Diagramm sind mit rechnerisch 10,9 px noch kleiner.

**Vorschlag.** Sieben feste Größen als Variablen:

| Größe | Wofür |
|---|---|
| 13 | Beschriftungen, Achsen |
| 14 | Nebentext |
| 16 | Text, Knöpfe, Felder |
| 18, halbfett | Kartentitel, Übungsname |
| 22, fett | Abschnitte, Kennzahlen |
| 28, fett | Seitentitel, Hauptwert |
| 60 | Timer |

**Warum.** Einheitliche, sorgfältige Ausführung ist eine der vier Seiten, nach denen Menschen Gestaltung beurteilen [3]. Viele Textgruppen erhöhen die empfundene Komplexität, und hohe Komplexität senkt das Gefallen deutlich [2].

### 4. Knöpfe zweiter Reihe sichtbar machen

**Befund.** "Starten" und "Alle fertigen Vorlagen" heben sich im hellen Design mit 1,06 : 1 vom Hintergrund ab, also fast gar nicht.

**Vorschlag.** `.sec` auf der Seite bekommt Kartenfarbe und eine dünne Linie. Kartenfarbe nutzt die App an drei Stellen schon ("Beenden", "Weitere anzeigen", "Muskeln im Verlauf"), es fehlt nur überall sonst.

**Warum.** Auf Seiten mit schwachen Bedienzeichen brauchten Nutzer 22 % mehr Zeit [NN/g](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty).

### 5. Dunkles Design: Flächen trennen

![Trainingsseite dunkel vorher und jetzt](design-review/training-dunkel.jpg)

**Befund.** Karte und Hintergrund liegen bei 1,07 : 1, im hellen Design bei 1,17. Karten verschwimmen mit der Seite. Der gewählte Reiter ist dunkler als seine Leiste und wirkt eingedrückt statt gewählt.

**Vorschlag.** Drei deutliche Stufen:

| Variable | vorher | jetzt |
|---|---|---|
| `--page` | `#090b0c` | `#0c0f10` |
| `--card` | `#111415` | `#1a2022` |
| `--soft` | `#1b2022` | `#283033` |
| gewählter Reiter | `#111415` | `#465256` |
| Karte zu Seite | 1,07 | 1,17 |
| Reiter zu Leiste | 1,12, dunkler | 1,67, heller |

Alle Texte erfüllen weiter den Mindestkontrast (102 Aufnahmen der umgesetzten App geprüft, hell und dunkel).

**Warum.** Gemeinsame Fläche ist eines der Prinzipien, nach denen wir Dinge als zusammengehörig sehen [4]. Das wirkt nur, wenn man die Fläche erkennt.

### 6. Verlauf: Diagramm ehrlicher und ruhiger

![Verlauf vorher und jetzt](design-review/verlauf.jpg)

**Befund.**
- Die gefüllte Fläche beginnt nicht bei null. 5.373 kg stehen rund 7,7-mal so hoch wie 4.012 kg, tatsächlich sind sie das 1,3-Fache.
- Achsenwerte sind krumm ("4.012,5"), und **die erste Ziffer ist links abgeschnitten**. Das ist ein echter Fehler.
- Drei Umschalter liegen übereinander, zwei sehen gleich aus und bedeuten Verschiedenes (Bereich, Zeitraum).
- "Ø 4.958 kg" lässt offen, wovon das der Durchschnitt ist.

**Vorschlag.** Balken ab null mit runden Werten, der gewählte Balken in Akzentfarbe, der Rest grau. Messgröße als Überschrift, Zeitraum leise darunter, dazu "Durchschnitt je Workout". Körpergewicht bleibt eine Linie, aber ohne Fläche, denn dort wäre null als Grundlinie sinnlos.

**Warum.** Position und Länge auf gemeinsamer Grundlinie werden am genauesten gelesen [5]. Ein betonter Balken macht die Aussage klarer [7].

### 7. Laufendes Workout: Pausenzeit nicht siebenmal

![Laufendes Workout vorher und jetzt](design-review/live-dunkel.jpg)

**Befund.** Mit laufender Pause steht "3:00" siebenmal auf dem Bildschirm: oben, je Übung, zwischen den Sätzen und im Balken. Dazu 46 Bedienelemente und 52 Texte. Es ist die vollste Ansicht, und man benutzt sie erschöpft und nebenbei.

**Vorschlag.** Die Linien bleiben, verlieren aber die Zahl, denn die steht schon am Übungsnamen. Die Restzeit oben erscheint nur, wenn der Balken aus dem Bild gescrollt ist. Übrig bleiben drei Stellen, und die nächste Übung rückt nach oben.

**Warum.** Hohe Komplexität drückt den Eindruck am stärksten [1] [2].

**Entscheidung nötig.** Die Linie mit Zeit ist bewusst von Strong übernommen. Eine Ausnahme wäre sinnvoll: Hat ein Satz eine andere Pause als eingestellt, sollte die Zahl stehen bleiben.

### 8. Leiste unten mit Symbol und Wort

**Befund.** Die Leiste besteht nur aus Text. Von den Preisträgern mit Leiste haben sechs Symbol und Wort: Gentler Streak, Headspace, Strava, SmartGym, Crouton, Tide Guide.

**Vorschlag.** Hantel, Balken, Liste über den Wörtern, 62 statt 56 px hoch. Zu sehen auf allen Bildern.

**Warum.** Symbol mit Beschriftung wurde als am einfachsten bewertet, Symbol allein anfangs am schlechtesten (Wiedenbeck 1999, nur Zusammenfassung gelesen). Vertrautes gefällt außerdem schneller [1].

### 9. Übung: Rekorde nach oben

![Übung vorher und jetzt](design-review/uebung.jpg)

**Befund.** Unter "Übersicht" und "Ausführung" stehen dieselben vier großen Bilder. Rekorde beginnen bei 638 px.

**Vorschlag.** In der Übersicht ein schmaler Streifen, Antippen öffnet die Großansicht wie bisher. Rekorde rücken auf 365 px. Groß bleiben die Bilder unter "Ausführung". Reiter und Reihenfolge bleiben wie beschlossen.

**Haken.** Beim ersten Kontakt mit einer Übung sind große Bilder nützlicher. Gute Regel: groß, solange es keine eigenen Werte gibt, danach als Streifen.

### 10. Trefferflächen

**Befund.** Unter 44 px liegen: ⋮ (40 × 44), "Info" (35 × 44), laufende Pause (335 × 36), Komma-Taste (42 × 52), Muskel-Knöpfe (38 hoch), Felder links/rechts (43 × 42).

**Vorschlag.** Mindestens 48 × 48 für alles, was man im Workout trifft, sonst 44. Bei ⋮ und "Info" genügt unsichtbarer Rand. Für die Pause reicht `min-height`.

**Warum.** Für den Daumen werden 9,2 bis 9,6 mm empfohlen [10], das sind rechnerisch etwa 58 bis 60 px. Im Gehen stieg die Fehlerquote um 23 %, größere Ziele glichen das fast aus, größerer Text nicht [9]. 48 px sind also ein Kompromiss, kein Ideal.

### 11. Muskeln: Lücken zeigen

**Befund.** "Kommt zu kurz: Obere Brust, … und 9 weitere" ist eine Liste, die man lesen muss. In der Monatsansicht nach Volumen ist fast die ganze Figur gleich orange. "Nichts" und "ganz wenig" unterscheiden sich kaum (Farbabstand 8, die übrigen Stufen 32 bis 41).

**Vorschlag.** Balken je Gruppe wie in Vorschlag 1 mit einer Marke bei 5 Sätzen. Fehlende Muskeln auf der großen Figur mit Umriss statt Farbe zeigen. Die Farbskala selbst bleibt: Sie ist geordnet und auch bei Farbsehschwäche unterscheidbar (gerechnet), und die leichte Tönung für wenig Arbeit ist so beschlossen.

### 12 bis 15. Feinschliff

- **12 Erklärtexte.** Die Absätze unter "Vorlagen" und "Pläne" stehen dauerhaft da, auch nach 50 Workouts. Nur zeigen, solange es nichts Eigenes gibt.
- **13 Akzentfarbe.** Türkis heißt "antippbar" oder "gewählt", färbt aber auch "3×" in den Karten, "A" bei Aufwärmsätzen und Schrittnummern. Diese grau setzen.
- **14 Raster und Radien.** Im Verlauf beginnen Elemente an elf verschiedenen linken Kanten, neun Radien sind im Einsatz. Ziel: 8 / 16 / 24 px und Radien 8 / 12 / 16, dazu rund. Außerdem stößt "3 Monate" im Umschalter der Muskeln an "Monat", kürzer wäre "Quartal".
- **15 Dunkelrote Balken.** Im dunklen Design haben sie 1,72 : 1 zu ihrer Schiene. Das Rot erreicht selbst auf Schwarz nur 2,77. Es hilft also nur eine helle Schiene (`#c9d1d3`: 4,89). Orange verliert dort (1,91), deshalb gering eingestuft: Der Wert steht ohnehin daneben.

## Was so bleiben sollte

- Textkontrast: keine Verstöße in 60 Aufnahmen. Der Prüfer hat drei absichtlich eingebaute Fehler gefunden.
- Die Figur und die einheitlichen Übungsbilder. Kein anderer Teil ist so eigenständig.
- Satztabelle, großer Ziffernblock, Ziffern gleicher Breite, Dialoge von unten.
- Gold nur für Rekorde, eine Akzentfarbe, ruhiger Ton.

## Was die Studien sagen

Im Volltext gezielt gelesen, also die Abschnitte zu Methode und Ergebnis, nicht von vorn bis hinten:

| Nr. | Studie | Ergebnis | Vorschlag |
|---|---|---|---|
| 1 | [Tuch u. a. 2012][p1] | Komplexität und Vertrautheit prägen das Urteil schon nach 50 ms. Schlicht und vertraut gewinnt | 7, 8 |
| 2 | [Reinecke u. a. 2013][p2] | 548 Personen, 450 Seiten: Farbigkeit, Komplexität und Person erklären 48 % des Gefallens nach 500 ms | 3, 7 |
| 3 | [Moshagen & Thielsch 2010][p3] | Vier Seiten von Ästhetik: Einfachheit, Vielfalt, Farbigkeit, Handwerk | 3, 14 |
| 4 | [Wagemans u. a. 2012][p4] | Nähe und gemeinsame Fläche gruppieren, Nähe nimmt mit dem Abstand stark ab | 5, 14 |
| 5 | [Heer & Bostock 2010][p5] | Position und Länge werden genauer gelesen als Winkel und Fläche | 6 |
| 6 | [Blascheck u. a. 2018][p6] | Auf einen Blick: Balken und Ring unter 0,3 s, runde Balken über 1,5 s | 1, 11 |
| 7 | [Ajani u. a. 2021][p7] | Aufräumen hilft, Betonen hilft mehr (24 Personen) | 1, 6 |
| 8 | [Legge & Bigelow 2011][p8] | Unter etwa 0,2° x-Höhe wird Lesen langsamer | 3 |
| 9 | [Schildbach & Rukzio 2010][p9] | Im Gehen 31 % langsamer, 23 % mehr Fehler. Größere Ziele helfen (16 Personen) | 10 |
| 10 | [Parhi u. a. 2006][p10] | Daumenziele 9,2 bis 9,6 mm, für rechte Daumen sind die linken Ecken oben und unten am unbequemsten | 10 |
| 11 | [Gouveia u. a. 2015][p11] | Über 70 % der Nutzung sind Blicke von etwa 5 s | 1 |
| 12 | [Epstein u. a. 2015][p12] | Pausen beim Aufzeichnen sind normal, Wiedereinstieg gehört zum Entwurf | 1 |
| 13 | [Epstein u. a. 2016][p13] | 141 Personen, die aufgehört hatten: Der Blick auf Erfolge kam besser an als der auf Hindernisse, bei wenig Daten lieber Zusammengefasstes | 1 |

Nur Zusammenfassung oder Sekundärquelle gesehen, deshalb nirgends allein tragend: Tractinsky u. a. 2000, Lavie & Tractinsky 2004, Rosenholtz u. a. 2007, Miniukovich & De Angeli 2015, Strobelt u. a. 2016, Wiedenbeck 1999, Healey & Enns 2012, Crameri u. a. 2020, Piepenbrock u. a. 2014, Gouveia u. a. 2016. Zu Dobres u. a. 2016 waren keine Ergebnisse zugänglich.

## Was die Preisträger machen

Beurteilt nach bis zu sechs heutigen Store-Bildern je App, nicht nach eigener Benutzung. Store-Bilder sind Werbung und können neuer sein als die ausgezeichnete Fassung.

| App | Preis | Was sich übertragen lässt |
|---|---|---|
| [Gentler Streak][a1] | Apple Design Award 2024 | Ein Satz deutet den Stand, eine Hauptgrafik |
| [Tide Guide][a2] | Apple Design Award 2026 | Die Gezeitenkurve ist der Bildschirm |
| [Moonlitt][a3] | Apple Design Award 2026 | Der Gegenstand selbst ist die Hauptsache |
| [Watch Duty][a4] | Apple Design Award 2025 | Karte zuerst, Details in Ebenen |
| [CapWords][a5] | Apple Design Award 2025 | Ein Objekt je Bildschirm |
| [Crouton][a6] | Apple Design Award 2024 | Farbe mit fester Bedeutung (Zeit) |
| [Bears Gratitude][a7] | Apple Design Award 2024 | Eigene Zeichnungen als Charakter |
| [Flighty][a8] | Apple Design Award 2023 | Grün pünktlich, rot verspätet, sonst neutral |
| [Any Distance][a9] | Apple Design Award 2023 | Große Zahlen, Medaillen als Abschluss |
| [Headspace][a10] | Apple Design Award 2023 | Leiste mit Symbol und Wort |
| [Duolingo][a11] | Apple Design Award 2023 | Ein großer Erfolgsmoment |
| [Slopes][a12] | Apple Design Award 2022 | Kennzahl groß, Einheit klein, Name darunter |
| [(Not Boring) Habits][a13] | Apple Design Award 2022 | Fortschritt als Weg zum Gipfel |
| [Halide][a14] | Apple Design Award 2022 | Bild zuerst, Bedienung am Rand |
| [CARROT Weather][a15] | Apple Design Award 2021 | Eine große Zahl, darunter ein Satz |
| [SmartGym][a16] | App Store Award 2023 | Direkter Vergleich: Training mit Symbolleiste |
| [Strava][a17] | App Store Award 2025 | Krafttraining: große Körperfigur, darunter vier Zahlen |
| [Tiimo][a18] | App Store Award 2025 | Laufende Aufgabe: ein Ring, ein Bild, eine Zahl |

Design Awards auf Apples Seiten nachgesehen ([2021][w21], [2022][w22], [2023][w23], [2024][w24], [2025][w25], [2026][w26]). Die drei App Store Awards nur über Suchtreffer auf Apples Newsroom bestätigt.

## Grenzen

- Aufnahmen aus Edge bei 375 × 812 mit Beispieldaten. **Nicht auf einem echten Handy geprüft**, auch nicht in der Sonne oder im Studio.
- Mit Nutzern getestet ist nichts davon. Ob es besser gefällt, ist eine begründete Vermutung.
- Die Studien 1, 2 und 3 untersuchten Webseiten, 7 und 5 allgemeine Diagramme. Die Übertragung auf eine Trainings-App ist mein Schluss.
- Millimeter sind mit 160 px je Zoll gerechnet, nicht am Gerät gemessen.

[p1]: https://research.google.com/pubs/archive/38315.pdf
[p2]: https://kgajos.seas.harvard.edu/papers/reinecke13aesthetics.pdf
[p3]: https://www.uni-muenster.de/OWMS/uploads/drafts_thielsch/pdf/moshagen_2010.pdf
[p4]: https://ruccs.sas.rutgers.edu/images/archive/personal-manish-singh/papers/Wagemans_etal_2012_I.pdf
[p5]: https://homes.cs.washington.edu/~jheer/files/2010-MTurk-CHI.pdf
[p6]: https://www.microsoft.com/en-us/research/uploads/prod/2018/08/GlanceableVis-InfoVis2018.pdf
[p7]: https://par.nsf.gov/servlets/purl/10350268
[p8]: https://legge.dl8.umn.edu/sites/legge.psych.umn.edu/files/2020-08/Legge%20Bigelow%202011%20Does%20size%20matter%20for%20reading%3F%20A%20review%20of%20findings%20from%20vision%20science%20and%20typography.pdf
[p9]: https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.100/institut/Papers/Prof_Rukzio/2010/SchildbachMobileHCI2010.pdf
[p10]: https://www.telerik.com/docs/default-source/blogs-docs/parhi-mobilehci06-pdf
[p11]: https://digital.lib.washington.edu/researchworks/bitstreams/784bfbab-2d8e-4da6-8885-e5c6145e7391/download
[p12]: https://my.eng.utah.edu/~cs5540/au16/readings/PersonalInformatics-Epstein2015.pdf
[p13]: https://homes.cs.washington.edu/~jfogarty/publications/ubicomp2016.pdf
[a1]: https://apps.apple.com/us/app/gentler-streak-workout-tracker/id1576857102
[a2]: https://apps.apple.com/us/app/tide-guide-charts-tables/id1406371071
[a3]: https://apps.apple.com/us/app/moonlitt-moon-phase-tracker/id6444718902
[a4]: https://apps.apple.com/us/app/watch-duty-wildfire-floods/id1574452924
[a5]: https://apps.apple.com/us/app/capwords-ai-visual-flashcards/id6738896465
[a6]: https://apps.apple.com/us/app/crouton-recipe-manager/id1461650987
[a7]: https://apps.apple.com/us/app/bears-gratitude/id6443609622
[a8]: https://apps.apple.com/us/app/flighty-live-flight-tracker/id1358823008
[a9]: https://apps.apple.com/us/app/any-distance-running-tracker/id1545233932
[a10]: https://apps.apple.com/us/app/headspace-sleep-meditation/id493145008
[a11]: https://apps.apple.com/us/app/duolingo-learn-languages/id570060128
[a12]: https://apps.apple.com/us/app/slopes-ski-snowboard/id643351983
[a13]: https://apps.apple.com/us/app/not-boring-habits/id1593891243
[a14]: https://apps.apple.com/us/app/halide-mark-iii-pro-camera/id885697368
[a15]: https://apps.apple.com/us/app/carrot-weather-alerts-radar/id961390574
[a16]: https://apps.apple.com/us/app/smartgym-gym-home-workouts/id922744883
[a17]: https://apps.apple.com/us/app/strava-run-bike-walk/id426826309
[a18]: https://apps.apple.com/us/app/tiimo-to-do-list-planner/id1480220328
[w21]: https://developer.apple.com/design/awards/2021/
[w22]: https://developer.apple.com/design/awards/2022/
[w23]: https://developer.apple.com/design/awards/2023/
[w24]: https://developer.apple.com/design/awards/2024/
[w25]: https://www.apple.com/newsroom/2025/06/apple-unveils-winners-and-finalists-of-the-2025-apple-design-awards/
[w26]: https://www.apple.com/newsroom/2026/06/apple-reveals-winners-of-the-2026-apple-design-awards/
