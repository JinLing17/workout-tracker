# Research: workout tracker apps

As of 2026-12-18. Many sources are blogs of app makers or affiliate sites. Prices and free limits differ by source and region, they are only a rough guide. Sections marked **[general knowledge]** come from general knowledge about training and are not backed individually.

---

## 1. The market at a glance

| App | Focus | Free | Paid (approx.) |
|---|---|---|---|
| **Strong** | plain, fast logger, good Apple Watch app | unlimited workout logging, **only 3 routines** | $4.99/month, $29.99/year, ~$99 lifetime |
| **Hevy** | logger + social feed, cross-platform | 4 routines, 7 custom exercises, 3 months of graph history | $2.99–4.99/month, ~$24–40/year, $74.99 lifetime |
| **Fitbod** | AI generates workouts based on recovery/equipment | no real free version (only a short trial) | ~$16/month, ~$96/year |
| **Alpha Progression** | hypertrophy, suggests weight+reps per set | logging + showing the last values | Pro: plan generator, progression suggestions, analytics |
| **RP Hypertrophy** | mesocycles, volume controlled by feedback (pump, fatigue) | – | subscription, 45+ ready-made plans |
| **Boostcamp** | ready-made programs by known coaches, auto-progression | generous | Pro |
| **FitNotes / HeavySet / Jefit** | classic loggers, partly local without a cloud | mostly completely free | little |

The typical pattern: **logging is free, limits and analysis cost money.** People pay for unlimited routines, the full history in graphs, body measurements, calculators and automatic progression.

---

## 2. Feature catalog

### Core (free everywhere)
- Start a live workout, add exercises, check off sets with weight × reps
- **Values of the last session** next to every set ("Previous" column), often pre-filled as a placeholder
- Rest timer that starts automatically after checking off a set
- Exercise library with images/animations and target muscles
- Workout history, calendar
- Templates/routines (often limited)
- Notes per exercise and workout

### Set types
- **Normal, warm-up set, drop set, set to failure** (in Hevy, for example, by tapping the set number)
- **Supersets / giant sets**: several exercises in turn, rest only after the round
- **RPE / RIR** per set (effort: RPE 10 = failure, RIR = reps in reserve)

### Analysis (mostly paid)
- Graphs per exercise: estimated 1RM, best weight, volume
- Detect **personal records (PRs)** automatically (heaviest weight, best e1RM, most reps at weight X, most volume)
- Sets per muscle group per week, often as a muscle heat map
- Body weight and measurements, progress photos

### Tools
- **Plate calculator**: which plates on each side?
- **Warm-up calculator**: work out warm-up sets from the working weight
- 1RM calculator
- Several gyms with different equipment and weight steps (Alpha Progression)

### Progression / "coaching" (paid)
- **Double progression** (Boostcamp, Alpha Progression): at the same weight the reps go up until all sets reach the top of the range, then the weight goes up and the reps start again at the bottom. The weakest set decides the next target.
- Suggesting the next weight, rounded down to the available steps. If the jump is too big, more reps are suggested instead.
- AI-generated workouts based on muscle recovery (Fitbod)
- Mesocycle planning with a deload (RP)

### Around it
- Apple Watch / Wear OS, Live Activity on the lock screen
- Apple Health / Google Fit
- Social feed, sharing workouts (Hevy)
- CSV export and import (Hevy imports Strong data)
- Cloud sync, several devices

---

## 3. What users hate (reviews)

1. **Paywall frustration**: the app is "free", but the important features cost money. Strong's limit of 3 routines is mentioned often.
2. **Lock-in**: export is hard to find, only part of Pro, or incomplete. With Fitbod the history is gone after cancelling.
3. **Sync problems** between watch, phone and Health. Updates break the sync.
4. **No offline mode**: in a basement gym without a connection nothing can be logged.
5. **Data loss**: apps without a backup (e.g. FitNotes, local only) lose all data when reinstalled.

For an app of our own that means: **offline first, the data belongs to me, export possible at any time.**

---

## 4. What exactly to track? Details per exercise type

### 4.1 Basic data of a set
`weight`, `reps`, `set type` and optionally `RPE/RIR`, `note`, `timestamp`. A set is "done" once it is checked off, and only that starts the rest timer.

### 4.2 Exercise types need different fields **[general knowledge]**

| Type | Examples | Fields |
|---|---|---|
| Weight × reps | bench press, squat | kg, reps |
| Body weight | pull-up, dips, push-up | reps (body weight counts implicitly) |
| Body weight + added weight | weighted pull-ups | +kg, reps |
| Assisted | pull-up machine, band | −kg (assistance), reps |
| Time | plank, dead hang | seconds |
| Weight × time | farmer's walk (held) | kg, seconds |
| Weight × distance | farmer's walk, sled push | kg, meters |
| Cardio | treadmill, rowing, bike | time, distance, optionally heart rate/calories/level |
| Reps only | sit-ups, jumps | reps |

### 4.3 The tricky cases

**Dumbbells, one-sided exercises**
- Convention: **log the weight of one dumbbell**, not the sum (MyFitCoach and Fitbod label it "per arm", for example). What matters most is always doing it the same way.
- One-sided exercises (Bulgarian split squat, one-arm row): reps per side. Optionally record left and right separately to see imbalances.
- The app has to know for each exercise how to read the weight, so that volume and comparisons are right.

**Body weight, assisted**
- Apps solve this differently: Fitbod logs only the added weight, GymGoal includes the body weight automatically.
- The clean way: know the body weight of the day, log the added or assisting weight and calculate the **effective load** for e1RM/volume (body weight + added, or body weight − assistance).

**Barbell**
- Is the weight of the bar included? The standard bar weighs 20 kg, but there are also 15 kg bars, the EZ bar or a trap bar. **[general knowledge]**
- The plate calculator needs the plates available in your own gym.

**Machines and cables** **[general knowledge]**
- The weights are **not comparable** between gyms and manufacturers. So tie exercises to the gym or machine.
- Remember machine settings (seat height, pads, pin position). Otherwise it is annoying every single time.
- Cables: the ratio (1:1 vs. 2:1) changes the actual weight. Some stacks show levels instead of kg.

**Set types**
- **Warm-up sets** should not count towards volume, number of sets and PRs.
- **Drop sets**: one set with several weight/reps steps without rest. Usually counts as 1 set (or slightly more) for the muscle's set count.
- **Supersets**: the rest timer only runs after the last exercise of the group.
- Others: myo-reps, rest-pause, cluster sets. **[general knowledge]**

**Details of execution** (optional) **[general knowledge]**
- Tempo (e.g. 3-1-1-0), partial reps, reduced range of motion (ROM), grip variant, pause at the chest.
- Model variants cleanly: either as an exercise of its own ("close-grip bench press") or as an attribute. Whether PRs are comparable depends on it.

### 4.4 Derived figures

**Estimated 1RM (e1RM)**
- Epley: `1RM = w × (1 + r/30)`; Brzycki: `1RM = w × 36 / (37 − r)`. At 10 reps both are identical, below that Epley is slightly higher.
- It is most accurate at **2–10 reps** (best ~3–5). Above ~12–15 reps it becomes unreliable, so do not use such sets for e1RM.
- With RPE the estimate gets more accurate (RPE table: 5 reps @ RPE 8 ≈ 7RM performance). **[general knowledge]**

**Volume**
- Tonnage = Σ weight × reps (without warm-up sets). Useful for comparing within an exercise, not between exercises.
- **Hard sets per muscle per week** are considered the better figure for hypertrophy:
  - Convention: 1 set for the main muscle and **0.5 set for assisting muscles** (Stronger by Science, Hevy)
  - Orientation: ~10–20 sets/week/muscle, maintenance ~6. MEV/MRV are practical frameworks and individual, not fixed thresholds.
  - For this, every exercise in the database has to know its primary and secondary muscles.

**Kinds of PR**: best weight, best e1RM, best reps at weight X (rep PR), best set volume, best session volume.

---

## 5. UI/UX in the live workout

- In the gym the app is used **one-handed, sweaty, under strain and in poor light**. Hence large touch targets, large numbers and little typing.
- One row per set `Set | Previous | kg | Reps | ✓`. Pre-filled with the values from last time, so that one tap on ✓ is enough if nothing changed.
- The rest timer starts after ✓, shows which set is done and can be extended, shortened and skipped. Notification, lock screen and watch depend on **one** timer source, so that they do not drift apart.
- Mistakes have to be easy to correct: delete a set, reorder, swap an exercise.
- Closing screen with duration, volume and new PRs. That motivates.

---

## 6. Limits of this research

- **Videos were not watched.** The web search returned written reviews, comparisons, store descriptions and help articles.
- Reddit discussions hardly appeared in the search.
- Prices and limits are snapshots.

---

## Sources

- [Jefit: Fitbod vs Strong vs Jefit vs Hevy](https://www.jefit.com/blog/fitbod-vs-strong-vs-jefit-vs-hevy)
- [Hevy: Pro subscription help article](https://help.hevyapp.com/hc/en-us/articles/35119778922263-Hevy-Pro-Subscription-How-to-get-Pro-and-What-Does-It-Include)
- [Hevy: price comparison](https://www.hevyapp.com/hevy-pricing-comparison/)
- [Hevy vs Strong (Hevy)](https://www.hevyapp.com/compare/strong/)
- [SensAI: Strong App Review 2026](https://www.sensai.fit/blog/strong-app-review-2026)
- [Strong on the App Store](https://apps.apple.com/app/strong/id464254577)
- [Strive vs Strong](https://strive-workout.com/strive-vs-strong/)
- [Repreturn: Strong vs Hevy](https://repreturn.com/strong-app-vs-hevy/)
- [Setgraph: Hevy vs Strong 2026](https://setgraph.app/ai-blog/hevy-vs-strong-app-comparison-2026)
- [Strongsplit (App Store)](https://apps.apple.com/app/id6742700868)
- [HeavySet (App Store)](https://apps.apple.com/us/app/heavyset-gym-log-1rm-tracker/id1171500310)
- [FitNotes 2 (App Store)](https://apps.apple.com/us/app/fitnotes-2-gym-workout-log/id1538896016)
- [Alpha Progression (App Store)](https://apps.apple.com/us/app/gym-workout-alpha-progression/id1462277793)
- [RP Hypertrophy (App Store)](https://apps.apple.com/us/app/rp-hypertrophy/id1555614554)
- [Boostcamp: Auto-Progression](https://www.boostcamp.app/features/auto-progression)
- [MyFitCoach: weight for one-sided exercises (German)](https://intercom.help/myfitcoach/de/articles/5433056-wie-tracke-ich-das-gewicht-bei-einseitigen-ubungen)
- [Moves: per hand or combined?](https://intercom.help/moves-app/en/articles/9627435-do-i-log-weight-per-hand-or-combined-weight-for-an-exercise)
- [Fitbod help](https://help.fitbod.me/hc/en-us/articles/29486697282711)
- [Wikipedia: One-repetition maximum](https://www.Wikipedia.org/wiki/1RM)
- [PMC: 1RM prediction study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9465738/)
- [Topend Sports: 1RM](https://www.topendsports.com/testing/calculators/1repmax.htm)
- [RP: Training Volume Landmarks](https://rpstrength.com/training-volume-landmarks-muscle-growth/)
- [Stronger by Science: Volume](https://www.strongerbyscience.com/volume/)
- [Hevy: How many sets](https://www.hevyapp.com/how-many-sets/)
- [Apple HIG: Workouts](https://developer.apple.com/design/human-interface-guidelines/workouts)
- [Made Good Designs: Fitness App Design](https://madegooddesigns.com/fitness-app-design/)
- [unstar.app: what users want 2026](https://unstar.app/blog/health-fitness-app-reviews-what-users-really-want-2026)
- [justuseapp: FitNotes Reviews](https://justuseapp.com/en/app/1059245195/fitnotes-workout-tracker/reviews)
- [justuseapp: SmartGym Reviews](https://justuseapp.com/en/app/922744883/smartgym-gym-home-workouts/reviews)
