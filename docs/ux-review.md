# UX-Prüfung: Blick von außen

**Alle 17 Befunde sind entschieden und umgesetzt**, siehe [entscheidungen.md](entscheidungen.md). Der Text unten beschreibt den Stand davor.

Stand: 28.12.2026. Geprüft wurde `prototype/index.html` auf dem Stand von `ablaufbilder` (e888fba) im Browser bei 375 × 812 mit Berührung, hell und dunkel. Einzelne Punkte liefen im Emulator (Android 16) mit `app/workout-tracker-test.apk`. **Diese APK ist neuer als `ablaufbilder`:** Sie enthält schon einen Zwischenstand der Einstellungen. Befunde aus dem Emulator sind deshalb eigens markiert.

Belege: **nachgestellt** = in der laufenden App ausgelöst, **gemessen** = mit Zahl, **Code** = nur gelesen, **vermutet** = nicht geprüft.

## Kurzfazit

Der Kern ist stark: Ein Satz braucht oft nur ein Tippen, fast jedes Löschen lässt sich zurücknehmen, und ein laufendes Workout übersteht einen Neustart. Die Schwächen liegen am Rand des Trainings: **Daten sind schlecht abgesichert** (kein Weg zurück aus dem Export, "Leer anfangen" löscht auch Echtes), **Tippfehler werden zu Rekorden**, und die **Suche kennt weder englische Namen noch "ue"**. Das meiste davon ist klein zu beheben.

## Prüfliste

Ergebnis: ✔ erfüllt, ~ teilweise, ✘ nicht erfüllt, – nicht geprüft. Die Zahl verweist auf den Befund.

| Nr. | Kriterium | Quelle | Ergebnis |
|---|---|---|---|
| **Aufbau und Navigation** | | | |
| 1 | Zurück schließt immer nur die oberste Ebene, ohne Eingaben zu verlieren | [Android-Qualität][q] | ~ (15) |
| 2 | Häufige Aktionen liegen unten, im Bereich des Daumens. 49 % hielten das Handy mit einer Hand | [Hoober][hoober] | ~ (4) |
| **Gesten** | | | |
| 3 | Jede Zieh- oder Wischgeste hat eine Alternative durch Tippen | [WCAG 2.5.7][drag] | ✔ |
| 4 | Wischen löscht nur mit gut sichtbarem Rückgängig | [NN/g Wischen][swipe] | ✔ |
| 5 | Wischflächen kollidieren nicht mit der Zurück-Geste | [Edge-to-Edge][e2e] | ✔ Code |
| **Fehler und Rückgängig** | | | |
| 6 | Unumkehrbares wird bestätigt oder ist rückgängig machbar | [NN/g Bestätigung][confirm] | ~ (2, 9, 14) |
| 7 | Knöpfe nennen das Ergebnis, nicht "Ja" oder "OK" | [NN/g Bestätigung][confirm] | ~ (9) |
| 8 | Fehlerträchtige Eingaben werden begrenzt oder vor dem Speichern hinterfragt | [NN/g Heuristik 5][heur] | ✘ (5, 8) |
| 9 | Alles selbst Angelegte lässt sich ändern und löschen | [NN/g Heuristik 3][heur] | ✘ (6) |
| **Rückmeldung und Zustände** | | | |
| 10 | Antwort auf Tippen unter 0,1 s, spätestens unter 1 s | [NN/g Antwortzeiten][zeit] | ✔ |
| 11 | Fehler nennen Problem und Lösung | [NN/g Heuristik 9][heur] | ~ (3) |
| 12 | Leere Ansichten sagen, was hier erscheint und wie es losgeht | [NN/g Leerzustände][leer] | ~ |
| 13 | "Nichts gefunden" bietet einen Ausweg | [NN/g Suche][such] | ~ (7) |
| **Eingabe und Berührung** | | | |
| 14 | Berührflächen mindestens 48 dp, nie unter 24 px | [Android-Qualität][q], [WCAG 2.5.8][target] | ~ (13) |
| 15 | Letzte Werte sind eingetragen, ein unveränderter Satz braucht ein Tippen | Eigene [Recherche](recherche.md), Abschnitt 5 | ✔ |
| **Lesbarkeit** | | | |
| 16 | Text 4,5:1, großer Text 3:1, hell und dunkel | [WCAG 1.4.3][kon] | ✔ bis auf eine Stelle (17) |
| 17 | Bis 200 % Schriftgröße geht nichts verloren | [WCAG 1.4.4][resize] | ~ (17) |
| **TalkBack** | | | |
| 18 | Der Fokus bleibt nach einer Aktion an seiner Stelle | [WCAG 2.4.3][fokus] | ✘ (12) |
| 19 | Knöpfe und Dialoge haben Namen und Zustand | [WCAG 4.1.2][name] | ~ (12) |
| **Unterbrechung und Daten** | | | |
| 20 | Nach Hintergrund oder Neustart geht es an derselben Stelle weiter | [Android-Qualität][q] | ✔ bis auf den Alarm (16) |
| 21 | Daten überstehen Handywechsel, Neuinstallation und Defekt | [Android-Qualität][q], [Auto Backup][backup] | ✘ (1, 3) |
| **Einstieg und Benachrichtigung** | | | |
| 22 | Kein Vorspann. Man lernt beim Benutzen | [NN/g Einstieg][onb] | ✔, aber (2) |
| 23 | Erlaubnis wird im passenden Moment erbeten, Ablehnen führt nicht in eine Sackgasse | [Android-Erlaubnis][perm] | ~ (11) |

**Zu Trainings-Apps im Besonderen** gibt es wenig Forschung. In einer kleinen Studie (16 Personen, nur über die Zusammenfassung gelesen) machten Menschen beim Gehen [mehr Fehler beim Antippen][geh], größere Ziele halfen. [TandemTrack][tandem] fragte Wiederholungen direkt nach dem Satz ab, solange sie frisch im Kopf sind. Für schwitzige Finger habe ich keine belastbare Quelle gefunden. Die Seiten von Material 3 (Snackbar) und Apple (Workouts, Rückgängig) ließen sich nicht auslesen, darauf stützt sich hier nichts.

## Was schon gut ist

- **Kontrast:** 14 Ansichten in beiden Farbschemata gemessen, bis auf die alte Pausenzeit (17) erfüllt jeder Text seinen Grenzwert. Messung kontrolliert mit einem absichtlich zu blassen Text.
- **Wischen und Halten haben immer eine Alternative:** Satz löschen über die Satznummer, Verschieben über das Menü.
- **Neustart:** Nach hartem Beenden sind Uhr, Restpause und abgehakte Sätze wieder da (Emulator).
- **Tempo:** 1.000 Workouts bei vierfach gebremstem Prozessor: Abhaken 120 ms, Ziffer 27 ms, Verlauf öffnen 240 ms.
- **Schriftgröße 130 %** sitzt überall (Emulator, geprüft: Workout).
- **Import aus Strong** fragt bei Unklarem nach, statt zu raten, und entfernt nur die Beispieldaten.
- **Supersatz** sagt an, womit es weitergeht, und wandert beim Sortieren als Block.

## Befunde

Aufwand: klein = unter 20 Zeilen, mittel = eigener Baustein, groß = mehrere Stellen samt Android-Teil.

### Hoch

**1. Der Export ist keine Sicherung, denn nichts liest ihn wieder ein**
- Wo: Körper & Daten (künftig Einstellungen).
- Was: Die eigene Export-Datei wird abgelehnt mit "Das ist kein Strong-Export, den die App lesen kann" (nachgestellt). Zusätzlich steht `allowBackup="false"` im Manifest, Android sichert also nichts in die Cloud (Code). Handy verloren oder App gelöscht heißt: alles weg.
- Prinzip: Nr. 21. In der [Recherche](recherche.md) steht Datenverlust bei rein lokalen Apps schon als Grund für schlechte Bewertungen.
- Vorschlag: "Export einlesen" mit Vorschau (Anzahl Workouts, Zeitraum) und Rückgängig, dazu nach längerer Zeit ein stiller Hinweis "Letzter Export vor 60 Tagen". Aufwand: klein bis mittel.
- **Widerspruch zu "kein Server":** Android Auto Backup würde automatisch sichern, legt die Daten aber im Google-Konto des Nutzers ab. Das ist eine bewusste Entscheidung wert. Ob der Speicher der WebView dabei mitkommt, sagt die Doku nicht, das müsste man testen.

**2. Neue Nutzer starten mit 26 erfundenen Workouts, und "Leer anfangen" löscht auch die echten**
- Wo: Training beim ersten Öffnen, Körper & Daten.
- Was: Freunde sehen fremde Rekorde als ihre eigenen. Der Hinweis darauf steht ganz unten, bei 3.238 px, also rund vier Bildschirme tiefer (gemessen). Die Beispieldaten bestimmen auch Startgewichte, Vorschläge und Rekorde: Mein erstes echtes Workout ergab "Diesmal keine neuen Bestwerte". Wer erst danach auf "Leer anfangen" tippt, verliert auch sein echtes Workout und sein Körpergewicht. Es gibt keine Rückfrage, nur 5 Sekunden Rückgängig (nachgestellt).
- Prinzip: Nr. 6, 12.
- Vorschlag: Leer starten. "Beispieldaten ansehen" als kleiner Knopf im leeren Zustand. "Beispieldaten entfernen" nimmt nur `s…`, `m1`, `c1` und Einträge mit `demo` weg, die Logik gibt es schon im Import (`ganz` in `impDo`). Für das echte Leeren eine Rückfrage mit Zahl: "42 Workouts löschen". Aufwand: klein.

![Erster Start mit Beispieldaten, daneben Rekord durch vergessenes Komma](ux-review/beispieldaten-und-825.png)

**3. Unlesbare Daten werden mit Beispieldaten überschrieben, voller Speicher bleibt unbemerkt**
- Wo: Laden (`JSON.parse` mit leerem `catch`) und `save()`.
- Was: Nach absichtlich beschädigtem Speicher zeigt die App die Beispieldaten und speichert sie sofort über die alten (nachgestellt). Bei vollem Speicher erscheint ein Satz als abgehakt, fehlt aber nach dem Neustart, ohne Meldung (nachgestellt). Beides ist selten: 1.000 lange Workouts belegen rund 1 MB, die Grenze liegt laut [MDN][quota] bei etwa 5 MB. Der Schaden wäre aber vollständig.
- Prinzip: Nr. 11, 21.
- Vorschlag: Unlesbaren Text unter einem zweiten Schlüssel aufheben und eine Meldung mit "Rohdaten exportieren" zeigen. Schlägt das Speichern fehl, dauerhaft warnen. Aufwand: klein.

**4. "Kurze" Dialoge füllen den Bildschirm, die Knöpfe landen oben**
- Wo: Menü ⋮, Satzart, Pause, Timer, Filter, Beenden.
- Was: Das Menü ist 747 von 812 px hoch, sein Inhalt endet schon bei 352 px (gemessen, im Emulator ebenso: 772 von 839). Der Code will es niedrig (`dialog.short{height:auto}`), aber zwischen oben und unten eingespannt dehnt `auto` den Dialog. Mit einer Hand muss man für jede Option hochgreifen, und das Workout ist verdeckt.
- Prinzip: Nr. 2.
- Vorschlag: `height:fit-content` statt `height:auto`. Ausprobiert: Das Menü ist dann 307 px hoch und sitzt am Daumen. Aufwand: eine Zeile.

![Links heute, rechts mit fit-content](ux-review/dialog-hoehe.png)

**5. Ein vergessenes Komma wird zum Rekord**
- Wo: Ziffernblock.
- Was: "825" statt "82,5" wird ohne Hinweis übernommen, auch in die folgenden Sätze. Die Zusammenfassung feiert "Geschätztes 1RM 1.045 kg, bisher 98,2" (nachgestellt, Bild oben rechts). Der Fehler verdirbt danach Vorschlag, Diagramm und Rekorde.
- Prinzip: Nr. 8. Der Import prüft so etwas bereits (Dips über 60 kg).
- Vorschlag: Beim Abhaken nicht sperren. Liegt der Wert über dem Doppelten des bisherigen Bestwerts, kommt eine Meldung: "825 kg? Bisher 77,5" mit Knopf "82,5 nehmen". Aufwand: klein.

### Mittel

**6. Gespeicherte Workouts und eigene Übungen lassen sich nicht löschen**
- Was: In der Workout-Ansicht gibt es kein Löschen. Entfernt man alle Übungen, kommt "Ein Workout braucht mindestens einen Satz" (nachgestellt). Ein Testworkout bleibt für immer. Eigene Übungen kann man weder umbenennen noch löschen, und "Bankdrücken" ließ sich ein zweites Mal anlegen (nachgestellt).
- Prinzip: Nr. 9.
- Vorschlag: "Workout löschen" unten im Bearbeiten, mit Rückgängig. Bei eigenen Übungen "Bearbeiten" in der Übersicht, beim Anlegen auf gleiche Namen hinweisen. Aufwand: klein und mittel.

**7. Die Suche verfehlt naheliegende Wörter**
- Was (22 Begriffe nachgestellt): Null Treffer für "bench press", "deadlift", "pull up", "lat pulldown", "rdl", "bankdruecken", "klimmzuege" und "kurzhantel bank". Die Einstellungen decken englische Namen nur ab, wenn die App auf Englisch steht.
- Prinzip: Nr. 13.
- Vorschlag: Die englischen Namen aus `IMPN` mit durchsuchen, ä/ae, ö/oe, ü/ue gleichsetzen, Suchtext in Wörter teilen (alle müssen vorkommen). Aufwand: klein.

**8. Ein vergessenes Workout zählt 14 Stunden**
- Was: Mit einem um 14 Stunden vorverlegten Start zeigt die Uhr "840:07", gespeichert werden 840 min. Der Dialog "Workout beenden?" erwähnt es nicht (nachgestellt). Das verzerrt auch das Diagramm der Dauer. Beim Import ist genau dieser Fall schon gelöst.
- Prinzip: Nr. 8.
- Vorschlag: Liegt der letzte abgehakte Satz (`dt`) über 30 min zurück, im Dialog anbieten: "Ende um 18:42 (letzter Satz), 61 min". Uhr ab einer Stunde als 1:02:07. Aufwand: klein.

**9. "Beenden und speichern" speichert manchmal nichts und verwirft alles**
- Was: Ohne abgehakten Satz steht im Text "es wird nichts gespeichert", der Knopf heißt trotzdem "Beenden und speichern". Danach sind Übungen und getippte Werte weg, **ohne** Rückgängig, das es bei "Workout verwerfen" gibt (nachgestellt).
- Prinzip: Nr. 6, 7.
- Vorschlag: In diesem Fall Hauptknopf "Weiter trainieren", darunter "Workout verwerfen". Bei offenen Sätzen zusätzlich "Offene Sätze abhaken und speichern". Aufwand: klein.

![Beenden mit offenen Sätzen, rechts ohne erledigten Satz](ux-review/beenden.png)

**10. "Rückgängig" verschwindet zu früh**
- Was: Endet die Pause kurz nach dem Löschen, ersetzt "Pause vorbei, weiter geht es" die Meldung samt Knopf (nachgestellt, nach 4,1 statt 5 s). Bei zwei schnellen Löschungen ist nur die letzte umkehrbar (nachgestellt). Fünf Sekunden sind auch sonst knapp, wenn man gerade eine Hantel ablegt.
- Prinzip: Nr. 6.
- Vorschlag: Meldungen mit Rückgängig 10 s zeigen und nicht durch solche ohne Knopf ersetzen. Die Pause meldet sich ohnehin per Glocke. Aufwand: klein.

**11. Ohne Erlaubnis bleibt das Pausenende stumm, auch bei offener App**
- Was (Emulator): Die Frage erscheint sofort beim Start des Workouts, vor der ersten Pause und über der Übungsauswahl. Nach dem Ablehnen kommt einmal für 5 s "Ohne Benachrichtigungen kommt kein Pausen-Alarm", im Workout selbst steht nichts. Am Pausenende gab es keine Benachrichtigung. Da die Glocke an ihr hängt, kommt auch kein Ton (Code, nicht angehört).
- Prinzip: Nr. 23.
- Vorschlag: Erst beim ersten Abhaken fragen. Bei Ablehnung im Pausen-Dialog dauerhaft "Alarm ist aus" mit Weg in die Android-Einstellungen zeigen und die Glocke bei offener App selbst spielen. Aufwand: mittel.

**12. Nach jedem Tippen geht der Fokus verloren**
- Wo: überall auf den Hauptseiten, weil `render()` alles neu aufbaut.
- Was: Nach Abhaken, Ziffer, "+ Satz" und Reiterwechsel steht der Fokus auf `BODY` (8 von 8 Aktionen, nachgestellt). Mit TalkBack springt man dann vermutlich an den Seitenanfang (vermutet). Dialoge haben zudem keinen Namen (gemessen am Barrierefreiheitsbaum).
- Prinzip: Nr. 18, 19.
- Vorschlag: In `render()` das `data-a` des fokussierten Elements merken und danach wieder fokussieren, wie es `dtab` schon tut. Dialog per `aria-labelledby` mit der Überschrift verbinden. Aufwand: klein.

**13. Der Pausenknopf sitzt 3 px unter dem kg-Feld**
- Was: Die Zeit zwischen den Sätzen ist 56 × 24 px groß. Tippt man 4 px unter das kg-Feld, öffnet sich "Pause nach dem Satz" (gemessen). Das ist genau am Mindestmaß von WCAG und halb so hoch wie von Android empfohlen. Auch ⋮ ist mit 40 × 44 px knapp.
- Prinzip: Nr. 14.
- Vorschlag: Die Linie nur als Anzeige, geändert wird die Pause ohnehin über den Knopf neben dem Namen. ⋮ auf 48 px. Aufwand: klein.

**14. "Links und rechts zusammen loggen" löscht die rechten Werte**
- Was: Aus 10/6 Wdh. wird 10, nach dem Zurückschalten 10/10. Kein Hinweis, kein Rückgängig (nachgestellt).
- Prinzip: Nr. 6.
- Vorschlag: Rückgängig wie bei "Übung ersetzen". Aufwand: klein.

### Niedrig

**15. Zurück verwirft die Auswahl.** Zwei Übungen angetippt, Zurück gedrückt, Auswahl leer (nachgestellt). Ebenso der Name einer neuen Übung. Vorschlag: Auswahl bis zum nächsten Hinzufügen behalten. Aufwand: klein.

**16. Alarm fehlt nach hartem Beenden.** Nach `force-stop` läuft die Pause sichtbar weiter, bei Android ist aber kein Alarm mehr eingetragen (Emulator: vorher 2, danach 0). Nach einem Neustart des Handys vermutlich ebenso. Ursache: Beim Laden gilt der Alarm als schon gestellt (`timerEnd=rest.end`). Vorschlag: diese Zuweisung weglassen, dann stellt `syncTimer` ihn neu. Aufwand: eine Zeile.

**17. Kleinigkeiten bei der Lesbarkeit.** Bei 200 % Schrift stoßen Uhr und Pausenanzeige aneinander, "Workouts" ragt aus seinem Reiter (Emulator). Die Pausenzeit nach erledigten Sätzen hat nur 2,15:1 (gemessen). "RIR" wird im Workout nirgends erklärt, Freunde kennen das Kürzel womöglich nicht. Vorschlag: Reiter umbrechen lassen, `opacity:.5` streichen, beim ersten Mal "RIR: Wie viele wären noch gegangen?" zeigen. Aufwand: klein.

![Schriftgröße 130 % und 200 % im Emulator](ux-review/schriftgroesse.png)

## Nicht geprüft

- **Echtes Handy, echtes Training:** Schweiß, Licht, eine Hand. Das kann nur Fabian beurteilen.
- **TalkBack** selbst. Befund 12 beruht auf Fokus und Barrierefreiheitsbaum.
- **Glocke, Impulse, gesperrter Bildschirm, Anruf** während der Pause.
- **Löschen am rechten Rand** gegen die Zurück-Geste (nur Code). Geprüft ist Zurück vom linken Rand.
- **Export unter Android** (Speicherdialog), Import nur mit einer selbst gebauten Datei aus drei Zeilen.
- **Querformat** nur angesehen: benutzbar, aber mit Ziffernblock eng.
- **Zoom mit zwei Fingern** in der Großansicht. Geöffnet und gewischt wurde sie.
- **Mit den neuen Einstellungen** muss man 1, 2 und 11 noch einmal ansehen, sie berühren dieselben Stellen.

## Die fünf Änderungen mit dem besten Verhältnis

1. **`fit-content` für kurze Dialoge** (4): eine Zeile, spürbar bei jedem Menü und Timer.
2. **Leer starten und nur Beispieldaten entfernen** (2): schützt echte Daten und den ersten Eindruck bei Freunden.
3. **Eigenen Export wieder einlesen** (1): macht aus der Datei erst eine Sicherung.
4. **Suche mit englischen Namen, "ue" und mehreren Wörtern** (7): die Namen liegen in `IMPN` schon bereit.
5. **Rückfrage bei unglaubwürdigem Gewicht** (5): schützt Rekorde und Diagramme.

[q]: https://developer.android.com/docs/quality-guidelines/core-app-quality
[hoober]: https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php
[drag]: https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
[swipe]: https://www.nngroup.com/articles/contextual-swipe/
[e2e]: https://developer.android.com/develop/ui/views/layout/edge-to-edge
[confirm]: https://www.nngroup.com/articles/confirmation-dialog/
[heur]: https://www.nngroup.com/articles/ten-usability-heuristics/
[zeit]: https://www.nngroup.com/articles/response-times-3-important-limits/
[leer]: https://www.nngroup.com/articles/empty-state-interface-design/
[such]: https://www.nngroup.com/articles/search-no-results-serp/
[target]: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
[kon]: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
[resize]: https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html
[fokus]: https://www.w3.org/WAI/WCAG22/Understanding/focus-order.html
[name]: https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html
[backup]: https://developer.android.com/identity/data/autobackup
[onb]: https://www.nngroup.com/articles/mobile-app-onboarding/
[perm]: https://developer.android.com/develop/ui/views/notifications/notification-permission
[quota]: https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
[geh]: https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.100/institut/Papers/Prof_Rukzio/2010/SchildbachMobileHCI2010.pdf
[tandem]: https://dl.acm.org/doi/fullHtml/10.1145/3313831.3376616
