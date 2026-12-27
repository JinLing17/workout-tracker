# Recherche: Workout-Tracker-Apps

Stand: 18.12.2026. Viele Quellen sind Blogs der App-Hersteller oder Affiliate-Seiten. Preise und Free-Limits
unterscheiden sich je nach Quelle und Region, sie sind nur Richtwerte. Abschnitte mit **[Fachwissen]** stammen aus
Allgemeinwissen über Training und sind nicht einzeln belegt.

---

## 1. Der Markt im Überblick

| App | Ausrichtung | Free | Paid (ca.) |
|---|---|---|---|
| **Strong** | schlichter, schneller Logger, gute Apple-Watch-App | unbegrenzt Workouts loggen, **nur 3 Routinen** | $4.99/Monat, $29.99/Jahr, ~$99 Lifetime |
| **Hevy** | Logger + Social Feed, plattformübergreifend | 4 Routinen, 7 eigene Übungen, 3 Monate Graph-Historie | $2.99–4.99/Monat, ~$24–40/Jahr, $74.99 Lifetime |
| **Fitbod** | KI generiert Workouts nach Erholung/Equipment | keine echte Free-Version (nur kurzer Test) | ~$16/Monat, ~$96/Jahr |
| **Alpha Progression** | Hypertrophie, schlägt pro Satz Gewicht+Reps vor | Logging + letzte Werte anzeigen | Pro: Plan-Generator, Progressionsvorschläge, Analytics |
| **RP Hypertrophy** | Mesozyklen, Volumen über Feedback (Pump, Ermüdung) steuern | – | Abo, 45+ fertige Pläne |
| **Boostcamp** | fertige Programme bekannter Coaches, Auto-Progression | großzügig | Pro |
| **FitNotes / HeavySet / Jefit** | klassische Logger, teils lokal ohne Cloud | meist komplett free | wenig |

Das typische Muster ist: **Loggen ist gratis, Begrenzungen und Auswertung kosten Geld.** Bezahlt wird für unbegrenzte
Routinen, die volle Historie in Graphen, Körpermaße, Rechner und automatische Progression.

---

## 2. Feature-Katalog

### Kern (überall gratis)
- Live-Workout starten, Übungen hinzufügen, Sätze mit Gewicht × Wiederholungen abhaken
- **Werte der letzten Einheit** neben jedem Satz ("Previous"-Spalte), oft als Platzhalter vorausgefüllt
- Rest-Timer, der automatisch nach dem Abhaken eines Satzes startet
- Übungsbibliothek mit Bildern/Animationen und Zielmuskeln
- Workout-Historie, Kalender
- Templates/Routinen (oft begrenzt)
- Notizen pro Übung und Workout

### Satz-Typen
- **Normal, Aufwärmsatz, Drop-Set, Satz bis Muskelversagen** (in Hevy z. B. per Tipp auf die Satznummer)
- **Supersätze / Giant Sets**: mehrere Übungen abwechselnd, Pause erst nach der Runde
- **RPE / RIR** pro Satz (Anstrengung: RPE 10 = Versagen, RIR = Wiederholungen in Reserve)

### Auswertung (meist Paid)
- Graphen pro Übung: geschätztes 1RM, Bestgewicht, Volumen
- **Persönliche Rekorde (PRs)** automatisch erkennen (schwerstes Gewicht, bestes e1RM, meiste Reps bei Gewicht X, meistes Volumen)
- Sätze pro Muskelgruppe pro Woche, oft als Muskel-Heatmap
- Körpergewicht und Körpermaße, Progress-Fotos

### Werkzeuge
- **Scheibenrechner**: welche Hantelscheiben pro Seite?
- **Aufwärmrechner**: Aufwärmsätze aus dem Arbeitsgewicht berechnen
- 1RM-Rechner
- Mehrere Gyms mit unterschiedlichem Equipment und Gewichtsschritten (Alpha Progression)

### Progression / "Coaching" (Paid)
- **Double Progression** (Boostcamp, Alpha Progression): bei gleichem Gewicht steigen die Reps, bis alle Sätze das obere
  Ende des Bereichs erreichen, dann steigt das Gewicht und die Reps fangen wieder unten an. Der schwächste Satz bestimmt das nächste Ziel.
- Vorschlag des nächsten Gewichts, abgerundet auf die verfügbaren Gewichtsschritte. Ist der Sprung zu groß, werden stattdessen mehr Reps vorgeschlagen.
- KI-generierte Workouts nach Muskel-Erholung (Fitbod)
- Mesozyklus-Planung mit Deload (RP)

### Rundherum
- Apple Watch / Wear OS, Live Activity auf dem Sperrbildschirm
- Apple Health / Google Fit
- Social Feed, Workouts teilen (Hevy)
- CSV-Export und -Import (Hevy importiert Strong-Daten)
- Cloud-Sync, mehrere Geräte

---

## 3. Was Nutzer hassen (Reviews)

1. **Paywall-Frust**: Die App ist "free", aber die wichtigen Features kosten Geld. Strongs Limit von 3 Routinen wird oft genannt.
2. **Lock-in**: Export ist schwer zu finden, nur in Pro enthalten oder unvollständig. Bei Fitbod ist nach dem Kündigen die Historie weg.
3. **Sync-Probleme** zwischen Uhr, Handy und Health. Updates machen den Sync kaputt.
4. **Kein Offline-Modus**: Im Keller-Gym ohne Netz lässt sich nichts loggen.
5. **Datenverlust**: Apps ohne Backup (z. B. FitNotes, nur lokal) verlieren beim Neuinstallieren alle Daten.

Für eine eigene App heißt das: **offline zuerst, die Daten gehören mir, Export jederzeit möglich.**

---

## 4. Was genau tracken? Feinheiten pro Übungstyp

### 4.1 Grunddaten eines Satzes
`Gewicht`, `Reps`, `Satztyp` und optional `RPE/RIR`, `Notiz`, `Zeitstempel`. Ein Satz ist "erledigt", sobald er abgehakt ist,
und erst das startet den Rest-Timer.

### 4.2 Übungstypen brauchen unterschiedliche Felder **[Fachwissen]**

| Typ | Beispiele | Felder |
|---|---|---|
| Gewicht × Reps | Bankdrücken, Kniebeuge | kg, Reps |
| Körpergewicht | Klimmzug, Dips, Liegestütz | Reps (Körpergewicht zählt implizit) |
| Körpergewicht + Zusatzgewicht | gewichtete Klimmzüge | +kg, Reps |
| Assistiert | Klimmzug-Maschine, Band | −kg (Unterstützung), Reps |
| Zeit | Plank, Dead Hang | Sekunden |
| Gewicht × Zeit | Farmer's Walk (gehalten) | kg, Sekunden |
| Gewicht × Strecke | Farmer's Walk, Schlittenschieben | kg, Meter |
| Cardio | Laufband, Rudern, Rad | Zeit, Distanz, optional Puls/Kalorien/Stufe |
| Reps only | Sit-ups, Sprünge | Reps |

### 4.3 Die kniffligen Fälle

**Kurzhanteln, einseitige Übungen**
- Konvention: **Gewicht einer Hantel loggen**, nicht die Summe (MyFitCoach, Fitbod beschriften z. B. "pro Arm"). Wichtig ist vor allem, es immer gleich zu machen.
- Einseitige Übungen (Bulgarian Split Squat, einarmiges Rudern): Reps pro Seite. Optional links und rechts getrennt erfassen, um Dysbalancen zu sehen.
- Die App muss pro Übung wissen, wie Gewicht zu lesen ist, damit Volumen und Vergleiche stimmen.

**Körpergewicht, assistiert**
- Apps lösen das unterschiedlich: Fitbod loggt nur das Zusatzgewicht, GymGoal rechnet das Körpergewicht automatisch mit ein.
- Sauber ist: das Körpergewicht des Tages kennen, Zusatz- oder Assistenzgewicht loggen und für e1RM/Volumen die **effektive Last** (KG + Zusatz bzw. KG − Assistenz) berechnen.

**Langhantel**
- Ist das Stangengewicht enthalten? Die Standardstange wiegt 20 kg, es gibt aber auch 15 kg, die SZ-Stange oder eine Trap Bar. **[Fachwissen]**
- Der Scheibenrechner braucht die verfügbaren Scheiben des eigenen Gyms.

**Maschinen und Kabelzug** **[Fachwissen]**
- Die Gewichte sind zwischen Gyms und Herstellern **nicht vergleichbar**. Übungen deshalb ans Gym oder Gerät binden.
- Geräte-Einstellungen merken (Sitzhöhe, Polster, Pin-Position). Im Gym nervt das sonst jedes Mal.
- Kabelzug: Übersetzung (1:1 vs. 2:1) verändert das tatsächliche Gewicht. Manche Stacks zeigen Stufen statt kg.

**Satztypen**
- **Aufwärmsätze** sollten nicht in Volumen, Satzzahl und PRs einfließen.
- **Drop-Sets**: ein Satz mit mehreren Gewicht/Reps-Stufen ohne Pause. Zählt meist als 1 Satz (oder etwas mehr) für die Muskel-Satzzahl.
- **Supersätze**: der Rest-Timer läuft erst nach der letzten Übung der Gruppe.
- Weitere: Myo-Reps, Rest-Pause, Cluster-Sätze. **[Fachwissen]**

**Ausführungsdetails** (optional) **[Fachwissen]**
- Tempo (z. B. 3-1-1-0), Teilwiederholungen, verkürzter Bewegungsumfang (ROM), Griffvariante, Pause am Brustkorb.
- Varianten sauber modellieren: entweder als eigene Übung ("Bankdrücken eng") oder als Attribut. Davon hängt ab, ob PRs vergleichbar sind.

### 4.4 Abgeleitete Kennzahlen

**Geschätztes 1RM (e1RM)**
- Epley: `1RM = w × (1 + r/30)`; Brzycki: `1RM = w × 36 / (37 − r)`. Bei 10 Reps sind beide identisch, darunter liegt Epley etwas höher.
- Am genauesten ist es bei **2–10 Reps** (am besten ~3–5). Über ~12–15 Reps wird es unzuverlässig, solche Sätze also nicht für e1RM werten.
- Mit RPE lässt sich genauer schätzen (RPE-Tabelle: 5 Reps @ RPE 8 ≈ 7RM-Leistung). **[Fachwissen]**

**Volumen**
- Tonnage = Σ Gewicht × Reps (ohne Aufwärmsätze). Taugt für den Vergleich innerhalb einer Übung, nicht zwischen Übungen.
- **Harte Sätze pro Muskel pro Woche** gelten als die bessere Kennzahl für Hypertrophie:
  - Konvention: 1 Satz für den Hauptmuskel und **0,5 Satz für Hilfsmuskeln** (Stronger by Science, Hevy)
  - Orientierung: ~10–20 Sätze/Woche/Muskel, Erhalt ~6. MEV/MRV sind Praxis-Frameworks und individuell, keine festen Schwellen.
  - Dafür muss in der Übungsdatenbank jede Übung primäre und sekundäre Muskeln kennen.

**PR-Arten**: Bestgewicht, bestes e1RM, beste Reps bei Gewicht X (Rep-PR), bestes Satzvolumen, bestes Einheitsvolumen.

---

## 5. UI/UX im Live-Workout

- Im Gym wird **einhändig, verschwitzt, unter Anstrengung und bei schlechtem Licht** bedient. Daher große Touch-Ziele, große Zahlen und wenig Tippen.
- Pro Satz eine Zeile `Satz | Vorher | kg | Reps | ✓`. Vorbefüllt mit den Werten vom letzten Mal, sodass ein Tipp auf ✓ reicht, wenn alles gleich geblieben ist.
- Rest-Timer startet nach ✓, zeigt an, welcher Satz fertig ist, und lässt sich verlängern, verkürzen und überspringen.
  Benachrichtigung, Sperrbildschirm und Uhr hängen an **einer** Timer-Quelle, damit sie nicht auseinanderlaufen.
- Fehler müssen leicht korrigierbar sein: Satz löschen, umsortieren, Übung tauschen.
- Abschluss-Screen mit Dauer, Volumen und neuen PRs. Das motiviert.

---

## 6. Grenzen dieser Recherche

- **Videos konnte ich nicht ansehen.** Ich habe keinen Zugriff auf Video- oder Bildinhalte. Die Websuche lieferte schriftliche
  Reviews, Vergleiche, Store-Beschreibungen und Hilfe-Artikel. Wenn du Screenshots von Apps hast, die dir gefallen, kann ich die
  ansehen (Bilder lesen kann ich).
- Reddit-Diskussionen tauchten in der Suche kaum auf.
- Preise und Limits sind Momentaufnahmen.

---

## Quellen

- [Jefit: Fitbod vs Strong vs Jefit vs Hevy](https://www.jefit.com/blog/fitbod-vs-strong-vs-jefit-vs-hevy)
- [Hevy: Pro-Abo Hilfe-Artikel](https://help.hevyapp.com/hc/en-us/articles/35119778922263-Hevy-Pro-Subscription-How-to-get-Pro-and-What-Does-It-Include)
- [Hevy: Preisvergleich](https://www.hevyapp.com/hevy-pricing-comparison/)
- [Hevy vs Strong (Hevy)](https://www.hevyapp.com/compare/strong/)
- [SensAI: Strong App Review 2026](https://www.sensai.fit/blog/strong-app-review-2026)
- [Strong im App Store](https://apps.apple.com/app/strong/id464254577)
- [Strive vs Strong](https://strive-workout.com/strive-vs-strong/)
- [Repreturn: Strong vs Hevy](https://repreturn.com/strong-app-vs-hevy/)
- [Setgraph: Hevy vs Strong 2026](https://setgraph.app/ai-blog/hevy-vs-strong-app-comparison-2026)
- [Strongsplit (App Store)](https://apps.apple.com/app/id6742700868)
- [HeavySet (App Store)](https://apps.apple.com/us/app/heavyset-gym-log-1rm-tracker/id1171500310)
- [FitNotes 2 (App Store)](https://apps.apple.com/us/app/fitnotes-2-gym-workout-log/id1538896016)
- [Alpha Progression (App Store)](https://apps.apple.com/us/app/gym-workout-alpha-progression/id1462277793)
- [RP Hypertrophy (App Store)](https://apps.apple.com/us/app/rp-hypertrophy/id1555614554)
- [Boostcamp: Auto-Progression](https://www.boostcamp.app/features/auto-progression)
- [MyFitCoach: Gewicht bei einseitigen Übungen](https://intercom.help/myfitcoach/de/articles/5433056-wie-tracke-ich-das-gewicht-bei-einseitigen-ubungen)
- [Moves: pro Hand oder gesamt?](https://intercom.help/moves-app/en/articles/9627435-do-i-log-weight-per-hand-or-combined-weight-for-an-exercise)
- [Fitbod Hilfe](https://help.fitbod.me/hc/en-us/articles/29486697282711)
- [Wikipedia: One-repetition maximum](https://www.Wikipedia.org/wiki/1RM)
- [PMC: 1RM-Vorhersage-Studie](https://pmc.ncbi.nlm.nih.gov/articles/PMC9465738/)
- [Topend Sports: 1RM](https://www.topendsports.com/testing/calculators/1repmax.htm)
- [RP: Training Volume Landmarks](https://rpstrength.com/training-volume-landmarks-muscle-growth/)
- [Stronger by Science: Volume](https://www.strongerbyscience.com/volume/)
- [Hevy: How many sets](https://www.hevyapp.com/how-many-sets/)
- [Apple HIG: Workouts](https://developer.apple.com/design/human-interface-guidelines/workouts)
- [Made Good Designs: Fitness App Design](https://madegooddesigns.com/fitness-app-design/)
- [unstar.app: Was Nutzer wollen 2026](https://unstar.app/blog/health-fitness-app-reviews-what-users-really-want-2026)
- [justuseapp: FitNotes Reviews](https://justuseapp.com/en/app/1059245195/fitnotes-workout-tracker/reviews)
- [justuseapp: SmartGym Reviews](https://justuseapp.com/en/app/922744883/smartgym-gym-home-workouts/reviews)
