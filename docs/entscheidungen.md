# Design-Entscheidungen

Stand: 27.12.2026, aus dem gemeinsamen Durchgang. Hintergrund: [recherche.md](recherche.md).

## Fundament

| Thema | Entscheidung |
|---|---|
| Trainingsarten | Kraft, Muskelaufbau, Mobilität, Athletik; Cardio weniger wichtig, aber dabei |
| Orte | spielt keine Rolle. Es werden nur Workouts getrackt, der Unterschied liegt in den gewählten Übungen |
| Nutzer | ich und Freunde, jeder für sich |
| Plattform | Android nativ. iPhone als Web-App über den Browser (28.12.2026, siehe unten), keine native iOS-App |
| Pausen-Alarm | muss auch bei gesperrtem Handy kommen. Ausnahme Web-App: nur bei offener App |
| Daten | lokal auf dem Gerät, kein Konto, kein eigener Server, Export als Datei, dazu die verschlüsselte Android-Sicherung (siehe unten) |

## Tracking

- Anstrengung als RIR (0, 1, 2, 3, 4+), immer optional
- Supersätze/Zirkel, Drop-Sets/Rest-Pause, links/rechts getrennt, Aufwärmsätze
- Aufwärmsätze zählen nicht für Volumen, Rekorde und Vorschläge
- Isometrie (z. B. Dead Hang) ist ein eigener Typ: Haltezeit plus Last (Zusatz oder Unterstützung), mit Stoppuhr
- Mobilität: Haltezeit und Sätze
- Jede Übung hat einen Typ, der ihre Felder bestimmt

## Ablauf

- Workout startet leer, Übungen werden unterwegs ausgewählt. "Keine Pläne, keine Rotation" ist am 29.12.2026 aufgehoben, siehe [Woche und Pläne](#woche-und-pläne). Ein leeres Workout bleibt immer möglich
- Mobilität, Athletik und Cardio mal im selben Workout, mal als eigene Einheit
- Übungsauswahl: häufig und zuletzt genutzte zuerst, Suche, Filter nach Muskelgruppe
- Normalfall: letzte Werte. Steigerung nur, wenn die Daten sie klar hergeben, dann mit Begründung
- Alternativen ergeben sich aus der Übungsgruppe, niedrige Priorität

## Inhalte

- 80 bis 100 gängige Übungen plus eigene; weitere Wunschübungen folgen
- Pro Übung: Bild, Muskelkarte, Ausführungstipps, Variationen
- Muskelkarte zeigt einzelne Muskelstränge (z. B. obere/mittlere/untere Brust, drei Trizepsköpfe), getrennt nach Haupt- und Hilfsmuskel
- Bilder als eigene, realistische Zeichnungen. Die Zeichnungen zeigen nur die Ausführung. Geändert mit der 3D-Figur: sie färbt die arbeitenden Muskeln (Hauptmuskeln am dunkelsten, stabilisierende am hellsten)

## Auswertung

- Verlauf pro Übung mit Rekorden, Kalender, Körpergewicht
- Sätze pro Muskel und Woche: zuerst nicht gewählt, seit 29.12.2026 dabei, siehe [Woche und Pläne](#woche-und-pläne)

## Aussehen

- Live-Workout: siehe Abschnitt "Umbau Live-Workout"
- Ruhig und sachlich, eine Akzentfarbe, hell/dunkel folgt dem Handy

## Umbau Live-Workout (Vorbild Hevy)

Beschlossen am 27.12.2026, **im Prototyp umgesetzt** am 27.12.2026. In der Test-APK vom 27.12.2026 enthalten, im Emulator (Android 16, Gestensteuerung) geprüft, noch nicht auf einem echten Handy. Vorlagen: `docs/referenz/hevy-*.png`.

- Alle Übungen sind offen, fertige klappen auf eine Zeile zusammen, sobald man die nächste beginnt (so bleibt Zeit für RIR beim letzten Satz). Ersetzt die frühere Entscheidung "nur die aktive Übung ist aufgeklappt"
- Sätze als Tabelle: Satz, Zuletzt, kg, Wdh., Haken
- Eingabe über einen eigenen Ziffernblock in der App, Aufbau wie in den Vorlagen: Ziffern, Löschen, Ausblenden, +/−. Bei kg mit Komma und Pfeil zum Feld Wdh., bei Wdh. ohne Komma und mit grünem Haken. Der Haken schließt den Satz ab, startet die Pause und blendet den Ziffernblock aus
- Satzart (Aufwärmen, Drop, Rest-Pause) über Antippen der Satznummer. Unter der Tabelle stehen nur "+ Satz" und "+ Aufwärmsatz"
- RIR: nach dem Abhaken erscheint unter dem Satz eine Leiste 0 bis 4+, die man ignorieren kann. Antippen eines fertigen Satzes öffnet sie wieder, Auswählen schließt sie. Bei offener Leiste ändert Tippen auf kg oder Wdh. die Werte
- Oben: Dauer, Volumen, Anzahl Sätze und eine kleine Körperfigur
- Körperfigur besser dargestellt als bei Hevy, Antippen öffnet eine genauere Ansicht: große Vorder- und Rückseite, eingefärbt nach Sätzen pro Muskel in diesem Workout. Tippen auf einen Muskel zeigt die beteiligten Übungen
- Satz nach links wischen löscht ihn: roter Bereich mit Papierkorb wächst hinter der Zeile, ab der Schwelle sichtbarer Wechsel, Loslassen löscht, danach "Rückgängig". Keine Vibration. Nach rechts wischen macht nichts
- Namenszeile halten und ziehen ändert die Reihenfolge: dabei schrumpfen alle Übungen auf ihre Namenszeile, beim Loslassen öffnen sie wieder. Supersätze wandern als Block
- "+ Aufwärmsatz": ein Tippen fügt einen Aufwärmsatz mit halbem Arbeitsgewicht vor den Arbeitssätzen ein (wie bisher), erneutes Tippen einen weiteren
- Supersatz: kleines Verbinden-Symbol zwischen zwei benachbarten Übungen, Antippen verbindet oder trennt
- Pausenzeit: kleiner Knopf in der Namenszeile (z. B. 3:00), Antippen öffnet eine Schnellauswahl. Wird pro Übung gespeichert
- Standardpause 3 Minuten (bisher 2). Ausnahmen wie bisher: Halten und Mobilität 1 Minute, Cardio ohne Pause
- Links/rechts getrennt: Gewicht **und** Wdh. (bzw. Haltezeit) pro Seite, als zwei eng verbundene Felder unter einer gemeinsamen Überschrift. Zu Beginn sind beide Seiten gleich
- Standardmäßig getrennt: alle Bizepsübungen außer mit Lang- oder SZ-Stange, dazu weitere Übungen (siehe Annahmen). Pro Übung im Menü umschaltbar, die Wahl wird gespeichert
- Getrennt oder zusammen gilt je Eintrag (29.12.2026, Branch `pause-unten`, vorher für die Übung insgesamt): Maschinen wie der Beinbeuger gehen beides. Die Wahl im laufenden Workout ist zugleich die Vorgabe für das nächste. Beim Bearbeiten steht ein Eintrag so da, wie er gespeichert ist, und nur er wird umgestellt
- Umrechnung: 15 kg je Seite sind 30 kg zusammen. Beim Umstellen im laufenden Workout ändern sich vorgeschlagene Gewichte mit, eingetippte und erledigte bleiben. "Zuletzt", Steigerung, Rekorde, Kurve und die Rückfrage bei hohem Gewicht rechnen genauso um. Rekorde und Kurve stehen so da, wie die Übung zuletzt geloggt wurde, mit einem Satz dazu, wenn umgerechnet wurde. Gilt für Maschine, Kabel und Langhantel. Nicht für Kurzhanteln und Kettlebells, dort zählt immer das Gewicht einer Hantel, und nicht für Übungen, die von sich aus einseitig sind (`mal` in `index.html`)
- Im Verlauf einer Übung lassen sich Einträge mit einem Tippen umstellen ("Links/rechts trennen", "Zusammenlegen"), sobald nicht alle der Vorgabe entsprechen. Dort bleiben die Zahlen, wie sie sind: Der Export aus Strong kennt "je Seite" nicht, "15 kg" am Beinbeuger war je Bein gemeint
- Kurze Animationen im Live-Workout (rund 0,2 s), die nie das nächste Tippen aufhalten. "Bewegung reduzieren" im System schaltet sie ab
- Löschen per Wischen geht auch direkt vom rechten Rand: die App nimmt Satzzeilen dort von der Zurück-Geste aus (`EdgeSwipePlugin`). Android erlaubt höchstens 200 dp pro Rand, also rund 4 Zeilen: zuerst die der aktuellen Übung, dann weitere sichtbare. Links und neben allem anderen geht Zurück wie gewohnt
- Startgewicht für noch nie gemachte Übungen: 8 kg pro Seite bei getrennten Übungen (auf die Schrittweite gerundet), sonst 20 kg
- Nicht gewählt: Pausen-Knopf in eigener Zeile unter dem Namen, Notizen pro Übung, Hantelscheiben-Rechner (vorerst)

Annahmen von Claude, nicht einzeln abgefragt:

- Spalten richten sich nach dem Übungstyp (z. B. Haltezeit statt Wdh.)
- Antippen von "Zuletzt" übernimmt die Werte in den Satz
- +/− ändert kg um die Schrittweite der Übung, Wdh. um 1
- Nach einem Aufwärmsatz höchstens 1 Minute Pause (wie bisher)
- Geändertes Gewicht gilt beim Abhaken auch für die folgenden, noch unveränderten Arbeitssätze
- Körperfigur: unterstützende Sätze zählen für die Farbe halb, volle Farbe ab 5 Sätzen. Aufwärmsätze zählen nicht
- Haltezeit: Stoppuhr sitzt im Ziffernblock
- Links/rechts: Solange beide Seiten gleich sind, zieht rechts beim Eintippen links mit. "Weiter" bleibt auf derselben Seite, nur bei Haltezeiten geht es von links nach rechts
- Zusätzlich standardmäßig getrennt: Unterarmcurl, Seitheben, Frontheben, Vorgebeugtes Seitheben. Kurzhanteldrücken bleibt zusammen
- Volumen zählt beide Seiten, Rekorde nehmen die stärkere Seite
- Körpergewicht zählt beim Volumen mit (28.12.2026): Anteil je Übung mal Körpergewicht plus Last, Hilfe wird abgezogen. Klimmzug und Dips 100 %, Liegestütz 64 % (gemessen, Wurm u. a. 2010), die übrigen geschätzt nach den Anteilen der Körperteile (Tabelle `ANTEIL`). Nur die Last zählt bei Bandübungen, Y-T-W und eigenen Übungen. Halteübungen auf Zeit und Cardio haben kein Volumen. Es gilt das Körpergewicht vom Tag des Workouts, vor dem ersten Eintrag der erste. Ohne Eintrag zählt nur die Last, mit Hinweis statt geratenem Wert. Das geschätzte 1RM bei Klimmzug und Dips rechnet ebenso mit dem Gewicht vom Tag des Workouts und fehlt ohne Eintrag
- Verlauf, Körper: Körpergewicht und Größe mit Diagramm und Liste aller Einträge. Antippen ändert Datum und Wert oder löscht, "Anderer Tag" trägt nach. Je Tag ein Eintrag, Ersetzen und Löschen lassen sich rückgängig machen
- "Scottcurl" heißt jetzt "Preacher Curl" (Suche nach "Scott" findet ihn weiter), dazu neu "Preacher Curl mit SZ-Stange"

## Umbau Übungsdetails (Vorbild Hevy)

Beschlossen am 27.12.2026, **im Prototyp umgesetzt** am 27.12.2026 (Branch `uebungsdetails`). In der Test-APK enthalten, im Browser und im Emulator (Android 16) geprüft, noch nicht auf einem echten Handy.

- Drei Reiter: Übersicht (Bilder, Rekorde, Muskeln), Verlauf (Diagramm oben, darunter jedes Workout als Karte), Ausführung (Bilder, Tipps, Variationen). Keine Rangliste, da ohne Konto und Server
- Tippen auf den Übungsnamen im Workout öffnet die Übersicht, bei noch nie gemachten Übungen die Ausführung
- Nur Standbilder, zwei bis vier je Übung, siehe "Ablaufbilder, Großansicht und Filter". Animationen der Übungen sind vorerst gestrichen (27.12.2026), samt Umschalter und Pause-Knopf. Der Code dafür steht in der Git-Historie (bis `bec73b2`). Keine Bilder aus Hevy übernehmen
- Zusätzliche Kennzahlen bei Gewicht × Wiederholungen: Volumen je Satz und je Einheit. Beide Seiten zählen zusammen, Aufwärmsätze zählen nicht. Rekorde zeigen das Datum, an dem der Wert zuerst erreicht wurde
- Aussehen bleibt wie bisher (Farben, Schrift, hell/dunkel nach Handy), nur der Aufbau kommt von Hevy

## Aufbau, Timer und Zusammenfassung

Beschlossen am 27.12.2026, **umgesetzt** am 27.12.2026 (Branch `uebungsdetails`), in der Test-APK enthalten, im Browser und im Emulator geprüft, noch nicht auf einem echten Handy.

- Pausen-Timer (geändert am 29.12.2026, Branch `pause-unten`, vorher ein Balken zwischen den Sätzen wie in Strong und eine Restzeit neben der Uhr): Solange eine Pause läuft, steht unten eine feste Leiste mit Restzeit, −10, +10 und Überspringen. Sie sitzt auf allen drei Seiten direkt über der Navigation, beim Eintippen über dem Ziffernblock, und ist die einzige Stelle mit der Restzeit. Ein offener Dialog, z. B. die Übungsauswahl, verdeckt sie. Antippen der Zeit öffnet weiter den großen Timer. Zwischen den Sätzen bleibt nur eine Linie, mit einer Zeit nur dann, wenn sie von der Pause am Übungsnamen abweicht, z. B. nach Aufwärmsätzen
- Ende der Pause (geändert am 28.12.2026, vorher drei gleiche Impulse und eine einzelne lange Glocke): zwei und eine Sekunde vorher je ein kurzer Impuls, am Ende ein längerer zusammen mit der Glocke. Die Glocke sind zwei kurze Schläge direkt hintereinander wie im Boxring (`app/scripts/glocke.py`), seit 29.12.2026 um 3,5 dB lauter. Die App spielt sie selbst (`RestBell`): Als Ton der Benachrichtigung kam sie im Emulator rund eine Sekunde nach der Vibration. Während der Pause läuft dafür ein kleiner Dienst (`RestService`), weil Android 17 Ton aus dem Hintergrund sonst stumm schaltet. Auch bei gesperrtem Handy
- Glocke und Musik (29.12.2026): Läuft Musik, wird sie während der Glocke nur leiser und kommt danach zurück. Die Glocke läuft dann wie eine Navi-Ansage auf demselben Weg wie die Musik, also auch nur im Kopfhörer, und folgt der Medienlautstärke. Als Weckerton, wie vorher immer, gibt Android sie zusätzlich über den Lautsprecher aus und schaltet die Musik auf dem Kopfhörer dafür ganz stumm. Ohne Musik bleibt sie ein Weckerton: Sie kommt auch bei stummem Handy, die Lautstärke folgt dem Wecker. Gemessen im Emulator (Android 16) mit nachgebildetem Kabel-Kopfhörer: Musik 14 dB leiser, rund 2 s lang. Nicht geprüft: Bluetooth, echte Musik-Apps, Android 17. Hörbücher und Podcasts dürfen laut Android stattdessen kurz anhalten
- Jede Einheit und jede Übung ist eine eigene Karte auf abgesetztem Hintergrund. Feste Rollen: große fette Zahl = Wert, kleine graue Zeile = Bezeichnung, Gold = Rekord
- Workouts heißen nach den beiden Gruppen mit den meisten Sätzen (z. B. "Rücken & Brust")
- Drei Stufen je Übung (28.12.2026): Hauptmuskeln, unterstützende (bewegen mit) und stabilisierende (halten nur, z. B. Griff, Rumpf, Schulterblatt). In getrennten Blöcken: Hauptmuskeln groß und gefüllt, die anderen kleiner mit Farbpunkt. Die Zuordnung steht in `STR` in `index.html` und beruht auf Trainingswissen, nicht auf Messwerten je Übung
- Alle Diagramme (Verlauf, je Übung, Körpergewicht) zeigen den Durchschnitt je Zeitraum: Einzeln, Woche (Standard, ab Montag) oder Monat. Die Wahl gilt überall und bleibt gespeichert. Angezeigt werden die letzten 30 Punkte, im Verlauf die letzten 30 Wochen oder Monate, Lücken bleiben leer. Form siehe [Gestaltung](#gestaltung). Rekorde und die Workout-Karten zeigen weiter einzelne Werte
- Bereich Training: Hauptkarte mit deiner Woche und dem Startknopf, dann Vorlagen, Pläne und die letzten zehn Workouts als kurze Zeilen. "Weitere anzeigen" lädt je 20 nach, wie im Verlauf. Mit aktivem Plan steht dessen nächstes Workout in der Hauptkarte, die Woche darunter
- Bereich Verlauf: Diagramm oben (Volumen, Sätze oder Dauer), darunter alle Workouts. Kalender und Körper haben eigene Reiter
- Nach dem Beenden: Zusammenfassung mit den Rekorden zuerst (der erste groß, weitere darunter, je mit altem Wert), dann Dauer, Volumen, Sätze, trainierte Muskeln, Notiz und "Als Vorlage", Übungen. Bearbeiten und Wiederholen stecken im Menü ⋮. Aus dem Verlauf geöffnet stehen diese Knöpfe weiter oben
- Bilder der Übungen und Muskelkarte zeigen dieselbe Figur, Vorbild ist Strong (`docs/referenz/strong-*.png`): eine durchgehende helle Haut, unter der die Muskeln leicht sichtbar sind, kurzes dunkles Haar. Ohne Hose, damit Gesäß, Hüftbeuger, Adduktoren und untere Bauchmuskeln zu sehen sind; der Schritt ist glatt wie bei einer Puppe. In den Übungsbildern Hauptmuskeln dunkelrot, unterstützende orange, stabilisierende hellorange, Hintergrund immer weiß.
- Muskelkarte (Übung, laufendes Workout, Zusammenfassung, Verlauf): die Figur von vorn und hinten. Die App färbt die Muskeln selbst ein. Antippen nennt den Namen und umrandet genau diesen Muskel (vorn und hinten, beide Seiten), kein Kasten um das ganze Bild. Dazu passende Einträge auf derselben Seite werden mit umrandet: Muskelnamen, Zeilen der Satzliste und die Übungen eines gespeicherten Workouts. Nochmal oder daneben tippen hebt die Auswahl auf
- Muskelfarben überall gleich (Übungsbilder, Muskelkarte, Workouts, helles und dunkles Design): nichts = grau, dann hellorange, orange, dunkelrot. Mehr Arbeit ist immer dunkler. Vorher waren im dunklen Design die unterstützenden Muskeln dunkler als die Hauptmuskeln
- Trainierte Muskeln eines Workouts: Ein Satz zählt für Hauptmuskeln 1, unterstützend 0,5, stabilisierend 0,2 (`ANT`), Aufwärmsätze nicht. 1 und 0,5 entsprechen der in der Forschung üblichen Zählung ("fractional sets"), 0,2 ist unsere Annahme. Farbe und Balken folgen der Summe, dunkelrot ab 8 Sätzen. Wenig Arbeit ist nur leicht getönt, hellorange erst ab 2 Sätzen, orange ab etwa 5 (`HEAT`): vorher sah wenig Arbeit der vielen zu ähnlich und keiner zu unähnlich. Feste Skala, damit Workouts untereinander vergleichbar bleiben. Darunter die direkt trainierten Muskeln als Balken in drei Farben, die nur mitgearbeiteten klein, beides mit umgerechneten Sätzen. Antippen zeigt, welche Übung wie viel beiträgt. Dieselbe Ansicht im laufenden Workout und in der Zusammenfassung
- Der Muskelfilter der Übungssuche zeigt nur Übungen mit dem Muskel als Haupt- oder unterstützendem Muskel, stabilisierend zählt dort nicht
- Aufbau der Figur: Muskeln und Knochen aus Z-Anatomy (CC BY-SA 4.0, `modell/z-anatomy/`), kräftiger gemacht (`modell/kraeftig.py`, dort auch die Breite: 8 % schmaler als zuerst, der Hals auf die Breite des Kopfs gebracht, damit der Kopf zum Körper passt), darüber eine Haut gezogen (`modell/haut.py`). Kopf, Fäuste und Knochengewichte aus MakeHuman (CC0, `modell/mensch.py`). Verworfen: gezeichnete Muskelumrisse (wirkten wie Rüstungsplatten), aufgemalte Muskeln (flach), freiliegende Muskeln mit aufgesetztem Kopf (verstörend)
- Eine Figur, ein Mann, etwas weniger muskulös als zuerst; die Muskelstränge an Brust und Bauch liegen unter einer glatten Haut (`modell/gestalt.py`). **Verworfen am 28.12.2026: Frau als zweite Figur.** Sie war aus der männlichen Anatomie umgeformt und sah unnatürlich aus. Ein gleichwertiges offenes Muskelmodell einer Frau aus Körperscans gibt es nach unserer Suche nur für Hüfte und Beine; das modellierte Modell von CheRa (Sketchfab, CC BY) wollte Fabian nicht
- Griff: die Faust wird in `modell/faust.py` an eine Stange angepasst. Die Stange liegt im Handteller statt vorn in den Fingern, die Finger liegen dicht aneinander, der Daumen kommt von der Gegenseite und drückt auf Zeige- und Mittelfinger. Die Lage der Stange steht als `GRIFF`, `HOHL` und `SEIT` in `modell/figur.js` und wird beim Bauen ausgegeben. Das Handgelenk richtet die Stange bis 25° gerade
- Hände ohne Gerät sind offen (`offen:1` in `modell/posen.js`), auch verschränkte Arme und aufgestützte Hände. Bei einarmigen Übungen bleibt die freie Hand eine lockere Faust, weil ein Bild nur eine Handform kennt. Bilder nicht nur als kleine Vorschau prüfen: Fehler an Händen sieht man erst groß
- Dreht sich die Hand während der Übung (Arnold Press), zeigt ein Bild dazwischen die halbe Drehung. Sonst sieht es aus, als würde man umgreifen
- Kurze Meldungen stehen bei kleinen Fenstern über dem Fenster, nie auf dessen Knöpfen
- Griff messen statt ansehen: jede Faust muss die Stange umschließen. Die Kettlebell wird bei Goblet, Cossack mit Gewicht, Pistol mit Gewicht und Halo an beiden Seiten des Griffs gehalten, die Kurzhantel beim Überkopfstrecken liegt mit der oberen Scheibe auf beiden Handflächen
- Hand- und Sprunggelenk: Fuß und Hand ziehen die Haut nur direkt am Gelenk mit. Dazwischen liegt je ein halb gedrehter Knochen (`HALB` in `modell/figur.js`), sonst wird das Gelenk im Knick flach. Der Unterarm ist zur Hand hin gedreht und das Handgelenk 20 % dicker als in der Vorlage (`unterarm`, `handgelenk` in `modell/haut.py`)
- Boden: kein Körperteil liegt mehr als etwa 1 cm unter Boden oder Matte (Ausnahme Schwimmen, im Wasser). Im Zehenstand knicken die Zehen am Ballen ab (`zh` in `modell/posen.js`, Gewichte `fussgewicht` in `modell/bauen.py`). Flache Hände brauchen als Ziel mindestens 6 cm Höhe, auf der Matte 7 cm
- `python modell/bauen.py` erzeugt das Modell mit Fäusten, mit `HAND=offen` als Umgebungsvariable das mit flachen Händen (Liegestütz, Dehnen). `node modell/bilder.mjs` zeichnet daraus `prototype/bilder/` und `prototype/koerper.js` (beides nicht von Hand ändern). Stellungen und Geräte aller Übungen stehen in `modell/posen.js`. Die App selbst enthält kein 3D, nur die fertigen Bilder
- Lizenz: Z-Anatomy und BodyParts3D müssen in der App genannt werden (Einstellungen > Über die App), die daraus erzeugte Figur steht unter derselben Lizenz. Bilder aus Strong und Hevy sind nur Stilmuster, nichts daraus wird übernommen
- Alle 225 Übungen haben Bilder der Figur, auch die kleinen Vorschaubilder. Halteübungen und Ausdauer (außer Rudergerät) haben ein Bild, kleine Übungen für ein Gelenk Start und Ende, die übrigen einen Ablauf aus drei oder vier Bildern (`zeig` am Ende von `modell/posen.js`). Übungen aus drei Teilen (`teile`) haben ein Bild je Teil. Neue Übung: Eintrag in `EX` und Stellung in `modell/posen.js`, dann `bilder.mjs`. Eigene Übungen zeigen den Anfangsbuchstaben oder mit `bild` die Bilder einer anderen Übung

## Gestaltung

Beschlossen und **umgesetzt** am 29.12.2026 (Branch `gestaltung`), im Browser und im Emulator (Android 16) geprüft, noch nicht auf einem echten Handy. Grundlage mit Studien, Vorbildern und Vorher-Nachher-Bildern: [design-review.md](design-review.md).

- Schriftgrößen nur aus den Variablen `--f1` bis `--f8`: 13, 14, 16, 18, 22, 28, 60 (Timer) und 40 (nur der Rekord nach dem Workout). Abschnitte (22, fett) sind größer als Kartentitel (18)
- Radien 8, 12, 16 (`--r1` bis `--r3`), dazu rund. Abstände auf der Seite und in Karten 8, 16, 24, innerhalb kleiner Bauteile auch weniger oder 12
- Türkis heißt "antippbar" oder "gewählt", sonst nichts. Gold steht nur für Rekorde
- Knöpfe zweiter Reihe: auf der Seite Kartenfarbe mit dünner Linie, innerhalb von Karten grau ohne Linie
- Im dunklen Design sind Seite, Karte und graue Fläche deutlich getrennt, das gewählte Feld einer Leiste ist heller als die Leiste. Muskelbalken haben dort eine helle Schiene, sonst geht das Dunkelrot unter
- Leiste unten mit Symbol und Wort
- Was man im Workout trifft, ist möglichst 48 px groß, sonst mindestens 44. Ausnahme auf sehr schmalen Handys (320 px): Häkchen und Satznummer 40 px, getrennte Felder für links und rechts 37 px breit
- Verlauf: Balken ab null mit runden Achsenwerten, der gewählte Balken türkis, der Rest grau. Linien (je Übung, Körpergewicht) ohne gefüllte Fläche, denn dort beginnt die Achse nicht bei null
- Muskeln ohne Training in der Woche bekommen auf der großen Figur einen Umriss
- Übung, Übersicht: Mit eigenen Werten stehen die Ablaufbilder als schmaler Streifen da, ohne eigene Werte groß. Unter "Ausführung" immer groß. Bilder einer Reihe stehen immer auf einer Höhe, längere Beschriftungen wachsen nach unten
- Erklärtexte bei Vorlagen und Plänen nur, solange es nichts Eigenes gibt
- Der Umschalter der Muskeln sagt "Quartal" statt "3 Monate"

## Technik

- Alarme mit weniger als 5 s Vorlauf verschiebt Android, deshalb laufen kurze Reste direkt im `RestTimerPlugin`
- Android-App: Capacitor-Hülle in `app/`, die Oberfläche kommt aus `prototype/index.html` (einzige Quelle)
- Pausen-Alarm: eigenes Modul mit `AlarmManager.setAlarmClock`. Das fertige Benachrichtigungs-Plugin von Capacitor löst im Ruhezustand laut Doku nur einmal pro 9 Minuten aus
- Bauen: in `app/` `npm run sync`, dann in `app/android/` `gradlew assembleDebug` (JDK 21, SDK in `F:\Android\Sdk`)

## Noch offen

- Schwelle für Steigerungsvorschläge (im Prototyp: alle Arbeitssätze am oberen Ziel, letzter Satz mit RIR ≥ 1)
- Liste der zusätzlichen Wunschübungen

## Halten (Iso) und Liegestütz auf Griffen

- Jede Übung mit Wiederholungen gibt es auch mit Halten: Menü ⋮, "Halten (Iso)", dann 1 bis 10 Sekunden oder mehr. Gemeint ist Halten bei jeder Wiederholung an der schwersten Stelle
- Mit Halten hat eigene letzte Werte, eigenen Verlauf und eigene Rekorde (dazu "Haltezeit je Satz" = Wdh. × Sekunden), weil weniger Wiederholungen sonst wie ein Rückschritt aussehen. Einmal genutzt, steht es als eigener Eintrag in der Übungsliste. Technisch: id mit Endung `~h`, Sekunden als `h` am Satz
- Nicht bei Y-T-W, reinen Halteübungen, Sprüngen und Cardio
- "Liegestütz" ist auf dem Boden, "Liegestütz auf Griffen" ist eine eigene Übung, weil man tiefer kommt

## Gespeichertes Workout bearbeiten

- Verlauf, Workout öffnen, "Workout bearbeiten". Derselbe Bildschirm wie im Training, ohne Pausen und Abhaken: alle Sätze zählen, der Papierkorb löscht einen Satz. Datum und Dauer sind änderbar
- Auch aus dem Verlauf einer Übung: Karte antippen öffnet das Workout direkt bei dieser Übung. Nach Speichern, Abbrechen oder Zurück ist wieder derselbe Übungsverlauf offen
- Zurück-Geste beim Bearbeiten: ohne Änderung sofort zurück, sonst Frage "Speichern oder verwerfen"
- Gilt erst nach "Speichern", danach rückgängig machbar. "Abbrechen" lässt alles, wie es war. Ein laufendes Workout läuft im Hintergrund weiter
- "Zuletzt" zeigt nur Werte von vor diesem Workout. Rekorde rechnen sich neu
- "Übung ersetzen" im Menü ⋮, auch im laufenden Training. Gleiche Art von Übung behält alle Werte, bei anderer Art bleiben nur die Wiederholungen, dann bitte prüfen
- Menü ⋮ einer Übung in zwei Gruppen (29.12.2026, Branch `pause-unten`): oben "So wird geloggt" mit Zusammen oder Je Seite getrennt und Halten, jeweils mit dem Stand von jetzt. Darunter, was nur dieses Workout betrifft: Platz, nach oben, nach unten, ersetzen, entfernen. Symbole vor den Zeilen, Entfernen rot und zuletzt. Beim Verschieben bleibt das Menü offen, damit es über mehrere Plätze geht. Ein Supersatz zählt als ein Platz

## Import aus anderen Apps

- Einstellungen: CSV-Export aus Strong auswählen. Hevy und andere folgen
- Alle Übungen aus der Datei werden übernommen, nichts fällt still weg. Bekannte Namen werden zugeordnet (`IMPN` in `prototype/index.html`), jede Zuordnung ist vor dem Speichern änderbar
- Unklare Übungen stehen oben unter "Bitte entscheiden", erst nach allen Antworten lässt sich speichern. Unklar sind: Halten ohne Zeit, Dips mit mehr als 60 kg, negatives Gewicht, selbst benannte und unbekannte Übungen
- Für jede Übung aus dem Export gibt es eine Übung mit Bildern, dafür kamen 20 dazu. Kabel, Maschine und einarmig bleiben getrennt, weil die Gewichte nicht vergleichbar sind
- Workouts mit mehr als der doppelten üblichen Dauer (Median) wurden vermutlich nicht beendet. Vor dem Speichern wählen: Durchschnitt der anderen, so lassen oder einzeln eintragen
- Y-T-W-Heben: ein Satz hat drei Wiederholungszahlen (Y, T, W hintereinander), Rekord ist die Summe. Beim Import wird gefragt, ob drei Zeilen aus Strong ein Satz sind
- "hip flexor" ist "Hüftbeuger auf der Schrägbank" (bis 29.12.2026 "Sit-up auf der Schrägbank"): Füße eingehakt, der Oberkörper hebt sich mit geradem Rücken. "Sit-up" und "Hüftbeuger liegend" finden die Übung in der Suche. "Beinbeuger liegend" ist etwas anderes, die Maschine für die Oberschenkelrückseite
- Schon übernommene Workouts werden beim nächsten Mal übersprungen, die Zuordnung wird gemerkt. Erfundene Beispieldaten aus alten Ständen fallen weg
- Übungen je Seite: Strong kennt nur einen Wert, er gilt für beide Seiten. Pausenzeiten kommen mit, wenn hier noch keine eingestellt ist. Notizen werden nicht übernommen
- Exportdateien enthalten persönliche Daten und gehören nicht ins Git (`.gitignore`)
- Export: Einstellungen, "Export speichern" legt alles als JSON-Datei ab, den Ort wählt man im Dialog von Android. Die gewählten Zuordnungen stehen darin unter `impz`

## Ablaufbilder, Großansicht und Filter

Beschlossen und **umgesetzt** am 28.12.2026 (Branch `ablaufbilder`), im Browser geprüft, noch nicht auf einem echten Handy.

- Ablauf statt nur Start und Ende: Übungen, die oben beginnen (Liegestütz, Kniebeuge, Bankdrücken), zeigen auch den Weg zurück: Start, Ablassen, Unten, Wieder hoch. Komplexe Bewegungen (Power Clean, Push Press, Box Jump, Sprünge, Medizinball-Slam) haben eigene Zwischenhaltungen und sprechende Namen. Kleine Übungen für ein Gelenk bleiben bei zwei Bildern, weil ein drittes nichts Neues zeigt
- Technik: Haltung `m` ist die berechnete Mitte zwischen `a` und `b` oder eigens angegeben. Eine Haltung darf im Ablauf mehrfach vorkommen und wird nur einmal gespeichert
- Tippen auf das Bild einer Übung öffnet überall die Übung: Übungsliste, Auswahl, gespeichertes Workout, auch bei zugeklappten Übungen im laufenden Workout. In der Auswahl wählt der Name weiter aus
- In der Übung öffnet Tippen auf ein Bild die Großansicht: wischen blättert, doppelt tippen oder zwei Finger vergrößern. Bilder dafür 840 statt 560 Punkte breit
- Muskelnamen unter der Muskelkarte sind antippbar und markieren den Muskel im Bild, das dabei ins Sichtfeld rollt. Gilt für Übungen und Workouts
- Muskeln filtern in Stufen direkt über der Liste statt über ein Auswahlmenü (28.12.2026): Gruppe (Beine), dann Muskel (Quadrizeps), dann Teil (gerader Kopf). Jede Stufe ist für sich nutzbar, noch einmal antippen geht eine Stufe zurück. Ab dem Muskel zählt, was die Übung trainiert, nicht ihre Gruppe: zuerst als Hauptmuskel, dann unterstützend
- "Weitere anzeigen" lädt die Karten im Hintergrund, die App bleibt dabei bedienbar. Beim Wechsel des Reiters beginnt die Liste wieder bei zehn
- Jeder der 39 Muskeln (auch jeder Teil) hat mindestens drei Übungen, bei denen er Hauptmuskel ist (28.12.2026). Dafür kamen 101 Übungen dazu
- Varianten mit anderer Ausführung, Haltung oder anderem Gerät sind eigene Übungen, mit eigenem Verlauf. Sie stehen in der Ausführung unter "Varianten" mit Bild und lassen sich antippen. `FAM` in `index.html` legt fest, welche Übungen aufeinander verweisen
- Jede Übung hat drei bis vier Hinweise unter "So geht es": Einrichten, Bewegen, häufigster Fehler. Quellen und wie gut jede Übung belegt ist stehen in [ausfuehrung.md](ausfuehrung.md). Neue oder geänderte Hinweise dort eintragen.
- Was nur eine Kleinigkeit ändert (Halten, Griffbreite), bleibt Text unter "Kleine Abwandlungen"
- Jeder der 39 Muskeln hat mindestens zwei Steigerungen, bei denen er Hauptmuskel ist (28.12.2026). Sie stehen in der Ausführung unter "Steigerung", von leicht nach schwer, die aktuelle Übung ist markiert. `STEIG` und `STUFE` in `index.html`
  - Gleiche Bewegung mit Last, Hilfe oder anderem Hebel (Cossack Squat mit Gewicht) ist eine Stufe derselben Übung: eigenes Bild (`Übung_stufe` in `posen.js`) und Anleitung, wo das Gewicht hinkommt. Eingetragen wird sie bei der Übung, damit der Verlauf zusammenbleibt
  - Eine andere Bewegung (Pistol Squat) ist eine eigene Übung und lässt sich antippen
  - Bei Muskeln, die vor allem mit Gewichten trainiert werden, ist die nächste Stufe eine schwerere Art derselben Übung (langsam ablassen, Pause). Sie nutzt ein vorhandenes Bild
  - Wann es weitergeht, steht bei jeder der 225 Übungen, auch ohne eigene Stufen. Wiederholungen aus dem Zielbereich der Übung
- Übungen filtern nach Gerät und ob schon trainiert, zusätzlich zu Suche und Gruppe. Sortieren: Meine zuerst (Standard), Zuletzt gemacht, Lange nicht gemacht, Am häufigsten, Name. Die Sortierung bleibt gespeichert, Filter gelten bis zur nächsten Auswahl. Eigene Übungen können ein Gerät bekommen

## Woche und Pläne

Beschlossen und **im Prototyp umgesetzt** am 29.12.2026 (Branch `wochenplan`).

- Trainingsseite: "Letzte 7 Tage" mit einem Satz ("Zeit für Brust, Rumpf und Schultern"), sechs Balken je Muskelgruppe mit Marke bei 5 Sätzen und der Figur. Der Wert einer Gruppe ist der Durchschnitt ihrer großen Muskeln. Gezählt wird wie im Workout (1, 0,5, 0,2). Dunkelrot ab 12 Sätzen (`VOLLW`), zu kurz unter 5 (`KURZW`). Beides sind Richtwerte von uns, keine Vorgaben. Bei Muskeln aus mehreren Teilen zählt der Durchschnitt der Teile. Kleine und meist nur haltende Muskeln (Schienbein, Sägemuskel, Brachialis, Rotatoren, Unterarme, Hüftbeuger) stehen nie als "zu kurz" da
- Muskeln über die Zeit (umgesetzt am 29.12.2026, Branch `muskel-verlauf`): Antippen der Karte oder "Muskeln im Verlauf" unter Verlauf öffnet Woche, Monat, 3 Monate, Jahr oder Alles, mit Vor und Zurück. Zeiträume sind ganze Wochen von heute zurück (1, 4, 13, 52), keine Kalendermonate, damit Woche und Trainingskarte dasselbe zeigen. Gezählt wird immer der Durchschnitt je Woche, so gelten 12 und 5 überall. Trainingspausen zählen mit, die Zeit vor dem ersten Workout nicht. Die Tabelle "Im Verlauf" zeigt je Muskel eine Zeile und je Woche oder Block eine Spalte in den Farben der Figur, Antippen öffnet den Zeitraum. Vorschläge für Übungen gibt es nur beim aktuellen Zeitraum
- Belastung in Sätzen oder Volumen (umgesetzt am 29.12.2026, Branch `muskel-volumen`): Umschalter im laufenden Workout, im gespeicherten Workout und bei den Muskeln über die Zeit, die Wahl bleibt gespeichert. In der Ansicht Sätze steht das Volumen daneben. Volumen zählt mit denselben Anteilen (1, 0,5, 0,2). Weil sich Kilos verschiedener Muskeln nicht vergleichen lassen, misst sich jeder Muskel an seiner eigenen bisher besten Woche oder seinem besten Workout, das ist Dunkelrot. "Kommt zu kurz", Vorschläge, Pläne, Vorlagen und die kleinen Figuren zählen weiter Sätze: für Volumen gibt es keinen allgemeinen Richtwert, und Pläne haben keine Gewichte
- Sätze zählen nach Anstrengung (umgesetzt am 29.12.2026, Branch `saetze-anstrengung`). Anlass: über den Tag verteilte, lockere Klimmzüge zählten wie harte Sätze. Gewicht und Wiederholungen zählen dabei zusammen: Aus der besten Leistung der letzten 90 Tage (Last mal 1 + Wdh./30) ergibt sich, wie viele Wiederholungen mit der Last des Satzes möglich wären. Ab 60 % davon (`HART`) zählt er ganz, darunter anteilig. Die 60 % sind unsere Setzung, weil spätere Sätze durch Ermüdung kürzer und trotzdem hart sind. Drop-Sätze, Rest-Pause, 0 bis 3 Wiederholungen in Reserve und Sätze ohne Vergleich zählen ganz. Ohne bekannte Last (Band, kein Körpergewicht, Halteübungen) gilt der beste Wert mit mindestens diesem Gewicht. Das gilt überall, wo Muskeln in Sätzen gezählt werden, auch bei "Kommt zu kurz" und den Vorschlägen. Pläne und Vorlagen zählen ganze Sätze, die Kachel "Sätze" zeigt weiter die gemachten
- Volumen ist die Standardansicht der Muskelkarten (29.12.2026), Sätze die zweite
- Ein Plan hat einen Namen, 1 bis 14 Workouts und eine Zahl Workouts pro Woche. Ein Workout ist eine Liste von Übungen mit Zahl der Sätze, ohne Gewichte: die kommen beim Start vom letzten Mal.
- Vorlagen sind von Plänen getrennt (umgesetzt am 29.12.2026, Branch `vorlagen`, vorher war eine Vorlage ein Plan mit einem Workout). Eine Vorlage ist ein einzelnes Workout und steht mit "Starten" direkt auf der Trainingsseite, zuletzt benutzte oben, höchstens vier, der Rest hinter "Alle". Sie zählt nicht zum Plan und rückt ihn nicht weiter. Workouts aus einem Plan lassen sich als Vorlage kopieren. Alte Vorlagen (Plan mit einem gleichnamigen Workout) werden beim Start und beim Einlesen umgewandelt, ihre gemachten Workouts behalten den Namen
- Fertige Vorlagen (umgesetzt am 29.12.2026, Branch `fertige-vorlagen`): Die 13 Workouts der vier fertigen Pläne lassen sich einzeln ansehen und starten oder zum Anpassen in die eigenen Vorlagen kopieren. Sie kommen aus derselben Liste (`FERTIG`), werden also nicht doppelt gepflegt. Ohne eigene Vorlagen stehen vier davon auf der Trainingsseite, sonst hinter "Meine und fertige Vorlagen"
- Ein Plan steht auf der Trainingsseite und zeigt, was als Nächstes dran ist: der Reihe nach, unabhängig vom Wochentag. Ausgelassene Tage verschieben nur, nichts gilt als verpasst
- Jeder Plan zeigt die Muskeln pro Woche, was zu kurz kommt und passende Übungen, die sich mit einem Tippen dem kürzesten Workout hinzufügen lassen
- Vier fertige Pläne zum Übernehmen und Anpassen (`FERTIG`). So gewählt, dass kein großer Muskel unter 5 Sätze fällt. Zusammengestellt mit KI, nicht von Trainern geprüft
- Gespeicherte Workouts: "Wiederholen" beginnt es neu mit den letzten Werten, "Als Vorlage" speichert es als Vorlage oder nimmt es in einen Plan auf
- Vorschläge in der Übungsauswahl, solange nichts gesucht oder gefiltert ist: bis zu drei Übungen für das, was in den letzten 7 Tagen samt diesem Workout fehlt. Bekannte Übungen und Geräte zuerst, schwere Körpergewichtsübungen (`SCHWER`) nur, wenn man sie schon macht
- Pläne und Vorlagen sind im Export und beim Einlesen dabei. "Alles löschen" behält sie wie eigene Übungen

## Scheiben, Notizen, Pfund

Beschlossen und **im Prototyp umgesetzt** am 29.12.2026 (Branch `wochenplan`).

- Scheibenrechner: Taste im Ziffernblock beim Gewicht von Langhantelübungen. Zeigt je Seite so wenige Scheiben wie möglich. Geht es nicht auf, stehen die nächsten Gewichte darunter und darüber zum Antippen. Stange je Übung (Vorgabe 20 kg, SZ-Stange 10 kg), "Meine Scheiben" für alle Übungen, wählbar im Rechner und unter "Meine Geräte", mit eigenen Größen. Die Anzahl je Größe wird nicht begrenzt. Nicht bei T-Bar und Landmine, die nur an einem Ende beladen werden
- "Meine Geräte" in den Einstellungen: Scheiben, Stangen, Kurzhanteln (Gewicht einer Hantel, auch als Reihe von, bis, Schritt), Kettlebells, Medizinbälle und Widerstandsbänder (Kraft laut Aufdruck), 0,25 bis 200 in Viertelschritten, für kg und lb getrennt. Außer bei Scheiben und Stangen richten sich Plus und Minus, Steigerungen, Aufwärm- und Drop-Sätze danach. Beim Klimmzug mit Band zählt das Band als Hilfe, also negativ, die Steigerung geht zum dünneren Band. Maschinen und Kabelzüge haben keine Liste, weil sich ihre Stufen je Gerät unterscheiden. Beim schwersten eigenen Gewicht kommt kein Steigerungsvorschlag mehr. Nichts wird gesperrt: Eintippen geht immer, leere Liste heißt jedes Gewicht. Stufen mit Gewicht bei Körpergewichtsübungen sind nicht betroffen
- Notiz je Workout, bis 1000 Zeichen, während des Trainings und danach. Keine Notiz je Übung. Sie ist im Export und beim Einlesen dabei und wird nie übersetzt
- Einheit kg oder lb in den Einstellungen und bei der Einrichtung. Gespeichert wird immer in kg, umgerechnet wird nur Anzeige und Eingabe, deshalb ist Umschalten jederzeit möglich. Schritte in Pfund sind doppelt so groß wie in kg (2,5 kg wird 5 lb). Größe bleibt in cm

## Einstellungen und Sprache

Beschlossen und **umgesetzt** am 28.12.2026 (Branch `einstellungen`), im Browser und im Emulator geprüft, noch nicht auf einem echten Handy.

- Reglersymbol oben rechts auf allen drei Hauptseiten öffnet die Einstellungen: Sprache, Aussehen (System, hell, dunkel), Standardpause, Glocke, Vibration, Bildschirm anlassen, Daten (Export speichern und einlesen, alles löschen), Import aus Strong, Quellen der Figur. Der Reiter "Körper & Daten" im Verlauf heißt dafür nur noch "Körper"
- Sprachen: Deutsch (Standard, damit sich für niemanden ungefragt etwas ändert), Englisch oder "System", also wie das Handy. Andere Handysprachen als Deutsch ergeben dann Englisch
- Alle Texte bleiben in `index.html` auf Deutsch. `prototype/en.js` enthält die Übersetzung: Übungen mit Tipps und Variationen je Zeile, sonstige Texte als "Deutsch = English" mit {} für wechselnde Teile. Ein Beobachter übersetzt alles, was auf die Seite kommt. Neuer Text braucht dort eine Zeile, sonst erscheint er auf Englisch weiter deutsch
- Gespeichert wird immer dasselbe, unabhängig von der Sprache (Kennungen, deutsche Gruppennamen). Die Suche findet auf Englisch auch die deutschen Übungsnamen. Zahlen auf Englisch mit Punkt, Gewichte bleiben in kg
- Die Benachrichtigungen der Pause folgen der Sprache der App. Ohne Glocke kommt die Benachrichtigung am Ende lautlos
- "Alles löschen" behält die Einstellungen
- "Hinweis zu KI" unter "Über die App": was mit KI entstanden ist, was nicht, und dass Fachleute die Inhalte nicht geprüft haben. Bei neuen Inhalten oder einer Prüfung durch Fachleute anpassen
- Die Streifen hinter Status- und Navigationsleiste übernehmen die Farbe der Seite (`AppearancePlugin`), sonst wären die Symbole unsichtbar, wenn App und Handy verschieden hell sind

## Einrichtung beim ersten Start

Beschlossen und **umgesetzt** am 28.12.2026 (Branch `figur-und-einrichtung`), im Browser und im Emulator geprüft, noch nicht auf einem echten Handy.

- Drei kurze Schritte: Sprache und Aussehen; Größe und Körpergewicht; Pause, Glocke, Vibration, Bildschirm, Import aus Strong. Alles freiwillig, "Überspringen" beendet sie
- Größe und Gewicht werden als heutiger Eintrag im Verlauf gespeichert, nicht als eigene Einstellung
- Erscheint nur, wenn noch nichts gespeichert ist. Wer schon Daten hat, sieht sie nach dem Update nicht. Auch nach "Alles löschen" kommt sie nicht wieder
- Zurück geht einen Schritt zurück. Sprachwechsel lädt die Seite neu und bleibt in der Einrichtung

## Aus der UX-Prüfung

Beschlossen und **umgesetzt** am 28.12.2026 (Branch `ux-top-fuenf`), im Browser und im Emulator geprüft, noch nicht auf einem echten Handy. Grundlage mit allen 17 Befunden: [ux-review.md](ux-review.md).

- Kurze Dialoge (Menü, Satzart, Timer, Beenden) sind nur so hoch wie ihr Inhalt und sitzen unten am Daumen
- Die App startet leer und enthält keine Beispieldaten mehr, auch nicht auf Wunsch (28.12.2026). Reste aus früheren Ständen entfernt sie beim Start, eigene Daten bleiben. Für lokale Tests liefert `node app/scripts/testserver.mjs` den Prototyp mit erfundenen Daten. "Alles löschen" (früher "Leer anfangen") fragt vorher und nennt die Anzahl
- "Export einlesen" macht aus dem Export eine Sicherung. Es kommt dazu, was fehlt; was schon da ist, bleibt unverändert. Vorher Übersicht, danach rückgängig machbar. Sprache, Aussehen und Pausen-Einstellungen werden nicht übernommen, ein laufendes Workout auch nicht
- Suche: alle Wörter müssen vorkommen, Reihenfolge egal, "ue" gleich "ü". Durchsucht werden auch englische Namen, Namen aus Strong und Kürzel wie RDL. Gibt es höchstens zwei genaue Treffer, folgen "Ähnliche Treffer" mit Tippfehlern (einer ab 4 Buchstaben, zwei ab 8). Die Fundstelle steht fett in voller Schriftfarbe, der Rest grau. Passt nicht der Name, steht darunter, was gepasst hat. Beste Treffer oben, die gewählte Sortierung gilt bei Gleichstand
- Unglaubwürdiges Gewicht (mehr als das Doppelte des bisherigen Bestwerts, ohne Verlauf ab 500 kg, bei Körpergewichtsübungen ab 150 kg Zusatz): Rückfrage unter dem Satz, "82,5 kg nehmen" oder "Stimmt so". Sperrt nichts, die Pause läuft. Offene Rückfragen stehen auch im Dialog zum Beenden
- Workouts lassen sich unten beim Bearbeiten löschen, mit Rückgängig. Eigene Übungen haben in ihrer Ansicht "Übung bearbeiten". Unbenutzte werden gelöscht, benutzte nur ausgeblendet: Sie fehlen in der Auswahl, alte Workouts und Verlauf bleiben, "Wieder einblenden" steht in der Ansicht der Übung. Die Art (Gewicht, Zeit, ...) ist fest, sobald eine Übung benutzt ist. Gleicher Name: Hinweis, sperrt nichts
- Ist beim Beenden der letzte Satz über 30 Minuten her, wählt man das Ende: beim letzten Satz oder jetzt. "Alle abhaken und speichern" zählt dann bis zum letzten Satz
- Beenden mit offenen Sätzen bietet zusätzlich "Alle abhaken und speichern". Ohne erledigten Satz heißt der Hauptknopf "Weiter trainieren"
- Meldungen mit Rückgängig bleiben 10 Sekunden. Meldungen ohne Knopf verdrängen sie nicht, sie erscheinen als Zeile darüber
- Android fragt nach Benachrichtigungen erst beim Start der ersten Pause, und nur einmal. Ohne Erlaubnis läutet die Glocke trotzdem, im Timer steht dann ein Hinweis mit Weg in die Android-Einstellungen
- Die Pausenzeit zwischen den Sätzen ist nur noch Anzeige (seit 29.12.2026 nur bei abweichender Pause), geändert wird sie über den Knopf neben dem Übungsnamen. Sie ist nach erledigten Sätzen nicht mehr abgeblendet
- "Links und rechts zusammen loggen" hat Rückgängig. Angetippte Übungen bleiben in der Auswahl markiert, bis man sie hinzufügt oder das Workout endet
- Unlesbare Daten werden nicht überschrieben, sondern als Kopie aufgehoben (Hinweis auf der Startseite, als Datei speicherbar). Klappt das Speichern nicht, steht oben dauerhaft eine Warnung mit "Export speichern"
- Nach dem Öffnen stellt die App den Alarm einer laufenden Pause neu
- Vorlesefunktion: Der zuletzt benutzte Knopf behält nach dem Neuzeichnen den Fokus, Dialoge tragen ihren Titel als Namen. Mit TalkBack selbst noch nicht geprüft
- RIR wird beim ersten Mal mit einem Satz erklärt. Uhr, Reiter und Dialogtitel brechen bei sehr großer Schrift um

### Android-Sicherung

Beschlossen und **umgesetzt** am 28.12.2026, im Emulator (Android 16) geprüft: Nach Deinstallation und Neuinstallation sind Workouts und Einstellungen unverändert da. Nicht geprüft: der echte Weg über Google und der Umzug auf ein anderes Handy.

- Android legt die Daten automatisch im Google-Konto des Nutzers ab, etwa einmal pro Nacht, wenn die Sicherung am Handy eingeschaltet ist. Einen eigenen Server gibt es weiterhin nicht, der Export bleibt
- Nur verschlüsselt: Ohne Displaysperre und unter Android 8 wird nichts hochgeladen
- Gesichert wird nur der Speicher der Oberfläche (`backup_rules.xml`). Ob schon nach der Erlaubnis für Benachrichtigungen gefragt wurde, merkt sich Android je Gerät, nach einer Wiederherstellung fragt die App also neu

## Web-App für das iPhone

Beschlossen und **umgesetzt** am 28.12.2026 (Branch `iphone-web`). Geprüft in Edge mit iPhone-Kennung, auch ohne Server. Veröffentlicht bei Cloudflare (Workers, nur Dateien) unter `workout-tracker.fabiankievelitz.workers.dev`, siehe "Veröffentlichen". Cloudflare leitet `/index.html` auf `/` um, deshalb verpackt `sw.js` umgeleitete Antworten neu, sonst scheitert das zweite Öffnen. Dort zweites Öffnen und Start ohne Netz in Edge geprüft. **Nicht geprüft: echtes iPhone und Safari.** Die Adresse nicht wechseln, die Einträge hängen daran.

- Bauen: in `app/` `npm run web`, Ergebnis in `app/web/` (nicht im Git). Grundlage bleibt `prototype/index.html`; `web-app.mjs` ergänzt Manifest, Symbole und den Service Worker aus `sw.js`. Die Android-App enthält davon nichts
- Ohne Netz: Oberfläche sofort, die Bilder (rund 17 MB) lädt der erste Start im Hintergrund nach. Muss vollständig offline gehen (Vorgabe): Die Startseite zeigt den Stand in Prozent, bis alles da ist, danach steht in den Einstellungen "Offline bereit". Nach einem Abbruch lädt die App von selbst weiter. Eine neue Fassung gilt erst, wenn die App ganz geschlossen war, geladen werden dann nur geänderte Bilder
- Bewusst schwächer als Android: Das Pausenende meldet sich nur bei offener App und eingeschaltetem Bildschirm, das steht auch im Timer. Dokumentiert sind für Web-Apps nur Benachrichtigungen über einen Server, und den gibt es nicht. Vibration kann das iPhone im Browser nicht, der Schalter fehlt dort
- In Safari steht auf der Startseite der Hinweis, die App zuerst zum Home-Bildschirm hinzuzufügen: Safari darf Daten nach sieben Tagen Nutzung ohne Besuch der Seite löschen
- Die Einrichtung beim ersten Start kommt auf dem iPhone erst in der App vom Home-Bildschirm, nicht in Safari. Sonst verdeckt sie den Hinweis, und die Angaben landen am falschen Ort
- Export auf dem iPhone über das Teilen-Menü, eine automatische Sicherung gibt es nicht
- Braucht iOS 17.5 (Farben mit `light-dark()`), ältere Browser zeigen einen Hinweis. Bildschirm anlassen klappt vom Home-Bildschirm laut WebKit ab iOS 18.4
- Am iPhone zu prüfen: Glocke (auch im Lautlos-Modus und neben laufender Musik), Export und Einlesen, Abstände oben und unten, Start ohne Netz

### Veröffentlichen

Beschlossen und **umgesetzt** am 28.12.2026: ein Befehl am eigenen Rechner statt automatisch bei jedem Commit, damit ein Fehler nicht ungewollt bei allen landet.

- In `app/`: `npm run deploy`, zum Üben ohne Hochladen `npm run deploy:probe`. Einmalig vorher `npm install` und `npm run cloudflare:login`
- Gebaut wird immer der eingecheckte Stand von `main` in einem eigenen Ordner, egal welcher Branch offen ist. Dann läuft `web-test.mjs` (stummer Edge, 13 Prüfungen). Nur wenn alles stimmt, wird hochgeladen, danach werden alle Dateien mit der Seite verglichen
- Der Name in `app/wrangler.jsonc` ist Teil der Adresse. Nicht ändern, die Einträge der Nutzer hängen an der Adresse (am 28.12.2026 einmal von `fragrant-bread-fd8f` umbenannt)

### Sicherheit von Import und Eingaben

Geprüft am 28.12.2026 mit präparierten Dateien und Texten in Edge, deutsch und englisch: Es ließ sich kein Code einschleusen.

- Namen von Übungen haben höchstens 80 Zeichen, auch aus Dateien. Die englische Übersetzung hing sonst bei sehr langen Namen
- Kennungen wie `__proto__` oder `constructor` nimmt "Export einlesen" nicht an, gleichnamige Übungen aus Strong bekommen Anführungszeichen
- Die Web-App lässt nur eigene Skripte und nur Verbindungen zur eigenen Adresse zu (Content-Security-Policy aus `web-app.mjs`). Neue eigene Skripte in `index.html` nimmt `npm run web` von selbst auf, fremde Adressen müssten dort eingetragen werden. Die Android-App hat diese Regel nicht
- Texte aus Dateien oder Eingaben immer mit `esc()` in die Seite schreiben
