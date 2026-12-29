# UX review: a look from outside

**All 17 findings have been decided and implemented**, see [decisions.md](decisions.md). The text below describes the state before that.

As of 2026-12-28. Reviewed was `prototype/index.html` as of `ablaufbilder` (e888fba) in the browser at 375 × 812 with touch, light and dark. Single points ran in the emulator (Android 16) with `app/workout-tracker-test.apk`. **That APK is newer than `ablaufbilder`:** it already contains an intermediate state of the settings. Findings from the emulator are therefore marked separately.

Evidence: **reproduced** = triggered in the running app, **measured** = with a number, **code** = only read, **assumed** = not checked.

## In short

The core is strong: a set often takes a single tap, almost every deletion can be undone, and a running workout survives a restart. The weaknesses are at the edges of the training: **data is poorly protected** (no way back from the export, "Start empty" also deletes real entries), **typos become records**, and the **search knows neither English names nor "ue"**. Most of it is a small fix.

## Checklist

Result: ✔ met, ~ partly, ✘ not met, – not checked. The number refers to the finding.

| No. | Criterion | Source | Result |
|---|---|---|---|
| **Structure and navigation** | | | |
| 1 | Back only ever closes the topmost level, without losing input | [Android quality][q] | ~ (15) |
| 2 | Frequent actions are at the bottom, within reach of the thumb. 49 % held the phone with one hand | [Hoober][hoober] | ~ (4) |
| **Gestures** | | | |
| 3 | Every drag or swipe gesture has a tap alternative | [WCAG 2.5.7][drag] | ✔ |
| 4 | Swiping only deletes with a clearly visible undo | [NN/g swiping][swipe] | ✔ |
| 5 | Swipe areas do not collide with the back gesture | [Edge-to-edge][e2e] | ✔ code |
| **Errors and undo** | | | |
| 6 | Irreversible actions are confirmed or can be undone | [NN/g confirmation][confirm] | ~ (2, 9, 14) |
| 7 | Buttons name the result, not "Yes" or "OK" | [NN/g confirmation][confirm] | ~ (9) |
| 8 | Error-prone input is limited or questioned before saving | [NN/g heuristic 5][heur] | ✘ (5, 8) |
| 9 | Everything the user created can be changed and deleted | [NN/g heuristic 3][heur] | ✘ (6) |
| **Feedback and states** | | | |
| 10 | Response to a tap under 0.1 s, at the latest under 1 s | [NN/g response times][zeit] | ✔ |
| 11 | Errors name the problem and the solution | [NN/g heuristic 9][heur] | ~ (3) |
| 12 | Empty views say what appears here and how to begin | [NN/g empty states][leer] | ~ |
| 13 | "Nothing found" offers a way out | [NN/g search][such] | ~ (7) |
| **Input and touch** | | | |
| 14 | Touch targets at least 48 dp, never below 24 px | [Android quality][q], [WCAG 2.5.8][target] | ~ (13) |
| 15 | The last values are filled in, an unchanged set takes one tap | Own [research](market-research.md), section 5 | ✔ |
| **Legibility** | | | |
| 16 | Text 4.5:1, large text 3:1, light and dark | [WCAG 1.4.3][kon] | ✔ except in one place (17) |
| 17 | Nothing is lost up to 200 % font size | [WCAG 1.4.4][resize] | ~ (17) |
| **TalkBack** | | | |
| 18 | The focus stays in place after an action | [WCAG 2.4.3][fokus] | ✘ (12) |
| 19 | Buttons and dialogs have a name and a state | [WCAG 4.1.2][name] | ~ (12) |
| **Interruption and data** | | | |
| 20 | After the background or a restart it continues at the same place | [Android quality][q] | ✔ except for the alarm (16) |
| 21 | Data survives a new phone, reinstalling and a defect | [Android quality][q], [Auto Backup][backup] | ✘ (1, 3) |
| **First use and notifications** | | | |
| 22 | No intro. People learn by using it | [NN/g onboarding][onb] | ✔, but (2) |
| 23 | Permission is asked for at the right moment, refusing does not lead to a dead end | [Android permission][perm] | ~ (11) |

**On training apps in particular** there is little research. In a small study (16 people, only the abstract read) people made [more errors when tapping while walking][geh], larger targets helped. [TandemTrack][tandem] asked for the reps right after the set, while they are still fresh. No solid source was found for sweaty fingers. The pages of Material 3 (snackbar) and Apple (workouts, undo) could not be read, nothing here rests on them.

## What is already good

- **Contrast:** 14 views measured in both color schemes, every text meets its limit except the old rest time (17). The measurement was checked with a deliberately too pale text.
- **Swiping and holding always have an alternative:** deleting a set via the set number, moving via the menu.
- **Restart:** after a hard kill the clock, the rest and the checked sets are back (emulator).
- **Speed:** 1,000 workouts with the processor slowed down four times: checking off 120 ms, digit 27 ms, opening the history 240 ms.
- **Font size 130 %** fits everywhere (emulator, checked: workout).
- **Import from Strong** asks when something is unclear instead of guessing, and removes only the sample data.
- **Superset** announces what comes next and moves as a block when sorting.

## Findings

Effort: small = under 20 lines, medium = a building block of its own, large = several places including the Android part.

### High

**1. The export is not a backup, because nothing reads it back in**
- Where: Body & data (in future Settings).
- What: the app's own export file is rejected with "This is not a Strong export the app can read" (reproduced). In addition the manifest says `allowBackup="false"`, so Android backs up nothing to the cloud (code). Phone lost or app deleted means: everything gone.
- Principle: no. 21. The [research](market-research.md) already lists data loss in purely local apps as a reason for bad reviews.
- Suggestion: "Restore export" with a preview (number of workouts, period) and undo, plus a quiet note after a longer time, "Last export 60 days ago". Effort: small to medium.
- **Contradiction to "no server":** Android Auto Backup would back up automatically, but stores the data in the user's Google account. That deserves a deliberate decision. Whether the storage of the WebView is included is not stated in the documentation, it would have to be tested.

**2. New users start with 26 invented workouts, and "Start empty" also deletes the real ones**
- Where: Training on first opening, Body & data.
- What: friends see someone else's records as their own. The note about it is at the very bottom, at 3,238 px, about four screens down (measured). The sample data also determines starting weights, suggestions and records: my first real workout resulted in "No new bests this time". Anyone who taps "Start empty" only after that also loses their real workout and their body weight. There is no confirmation, only 5 seconds of undo (reproduced).
- Principle: no. 6, 12.
- Suggestion: start empty. "View sample data" as a small button in the empty state. "Remove sample data" only takes away `s…`, `m1`, `c1` and entries with `demo`, the logic already exists in the import (`ganz` in `impDo`). For really emptying it, a confirmation with a number: "Delete 42 workouts". Effort: small.

![First start with sample data, next to it a record caused by a forgotten decimal separator](ux-review/beispieldaten-und-825.png)

**3. Unreadable data is overwritten with sample data, full storage goes unnoticed**
- Where: loading (`JSON.parse` with an empty `catch`) and `save()`.
- What: after the storage was damaged on purpose, the app shows the sample data and immediately saves it over the old data (reproduced). With full storage a set appears checked off but is missing after the restart, without a message (reproduced). Both are rare: 1,000 long workouts take about 1 MB, the limit according to [MDN][quota] is about 5 MB. But the damage would be total.
- Principle: no. 11, 21.
- Suggestion: keep unreadable text under a second key and show a message with "Export raw data". If saving fails, warn permanently. Effort: small.

**4. "Short" dialogs fill the screen, the buttons end up at the top**
- Where: ⋮ menu, set type, rest, timer, filter, finishing.
- What: the menu is 747 of 812 px high, its content already ends at 352 px (measured, the same in the emulator: 772 of 839). The code wants it low (`dialog.short{height:auto}`), but clamped between top and bottom `auto` stretches the dialog. With one hand you have to reach up for every option, and the workout is covered.
- Principle: no. 2.
- Suggestion: `height:fit-content` instead of `height:auto`. Tried out: the menu is then 307 px high and sits at the thumb. Effort: one line.

![Left today, right with fit-content](ux-review/dialog-hoehe.png)

**5. A forgotten decimal separator becomes a record**
- Where: number pad.
- What: "825" instead of "82.5" is accepted without a hint, also into the following sets. The summary celebrates "Estimated 1RM 1,045 kg, previously 98.2" (reproduced, picture above on the right). The mistake then spoils suggestion, chart and records.
- Principle: no. 8. The import already checks for this kind of thing (dips above 60 kg).
- Suggestion: do not block checking off. If the value is more than double the previous best, a message appears: "825 kg? Previously 77.5" with the button "Use 82.5". Effort: small.

### Medium

**6. Saved workouts and own exercises cannot be deleted**
- What: the workout view has no delete. If you remove all exercises, "A workout needs at least one set" appears (reproduced). A test workout stays forever. Own exercises can be neither renamed nor deleted, and "Bench press" could be created a second time (reproduced).
- Principle: no. 9.
- Suggestion: "Delete workout" at the bottom when editing, with undo. For own exercises "Edit" in the overview, and a hint about identical names when creating one. Effort: small and medium.

**7. The search misses obvious words**
- What (22 terms reproduced): zero hits for "bench press", "deadlift", "pull up", "lat pulldown", "rdl", "bankdruecken", "klimmzuege" and "kurzhantel bank". The settings only cover English names when the app is set to English.
- Principle: no. 13.
- Suggestion: also search the English names from `IMPN`, treat ä/ae, ö/oe, ü/ue as equal, split the search text into words (all must occur). Effort: small.

**8. A forgotten workout counts 14 hours**
- What: with the start moved 14 hours earlier the clock shows "840:07", and 840 min are saved. The dialog "Finish workout?" does not mention it (reproduced). That also distorts the duration chart. The import already solves exactly this case.
- Principle: no. 8.
- Suggestion: if the last checked set (`dt`) is more than 30 min ago, offer in the dialog: "End at 18:42 (last set), 61 min". Clock from one hour on as 1:02:07. Effort: small.

**9. "Finish and save" sometimes saves nothing and discards everything**
- What: without a checked set the text says "nothing will be saved", yet the button is called "Finish and save". Afterwards exercises and typed values are gone, **without** the undo that "Discard workout" offers (reproduced).
- Principle: no. 6, 7.
- Suggestion: in this case the main button is "Keep training", below it "Discard workout". With open sets additionally "Check off open sets and save". Effort: small.

![Finishing with open sets, on the right without a completed set](ux-review/beenden.png)

**10. "Undo" disappears too early**
- What: if the rest ends shortly after deleting, "Rest is over, keep going" replaces the message together with its button (reproduced, after 4.1 instead of 5 s). With two quick deletions only the last can be undone (reproduced). Five seconds are short in any case when you are just putting down a dumbbell.
- Principle: no. 6.
- Suggestion: show messages with undo for 10 s and do not replace them with ones without a button. The rest announces itself with the bell anyway. Effort: small.

**11. Without permission the end of the rest stays silent, even with the app open**
- What (emulator): the question appears right at the start of the workout, before the first rest and on top of the exercise selection. After refusing, "Without notifications there is no rest alarm" appears once for 5 s, the workout itself says nothing. There was no notification at the end of the rest. Since the bell depends on it, there is no sound either (code, not listened to).
- Principle: no. 23.
- Suggestion: ask only when the first set is checked off. After a refusal permanently show "Alarm is off" in the rest dialog with a way to the Android settings, and play the bell itself while the app is open. Effort: medium.

**12. The focus is lost after every tap**
- Where: everywhere on the main pages, because `render()` rebuilds everything.
- What: after checking off, a digit, "+ Set" and switching tabs the focus is on `BODY` (8 of 8 actions, reproduced). With TalkBack you then presumably jump to the top of the page (assumed). Dialogs also have no name (measured in the accessibility tree).
- Principle: no. 18, 19.
- Suggestion: in `render()` remember the `data-a` of the focused element and focus it again afterwards, as `dtab` already does. Connect the dialog to its heading with `aria-labelledby`. Effort: small.

**13. The rest button sits 3 px below the kg field**
- What: the time between the sets is 56 × 24 px. If you tap 4 px below the kg field, "Rest after the set" opens (measured). That is exactly the WCAG minimum and half as high as Android recommends. ⋮ is tight as well with 40 × 44 px.
- Principle: no. 14.
- Suggestion: the line only as a display, the rest is changed with the button next to the name anyway. ⋮ to 48 px. Effort: small.

**14. "Log left and right together" deletes the right-hand values**
- What: 10/6 reps become 10, after switching back 10/10. No hint, no undo (reproduced).
- Principle: no. 6.
- Suggestion: undo as with "Replace exercise". Effort: small.

### Low

**15. Back discards the selection.** Two exercises tapped, back pressed, selection empty (reproduced). The same with the name of a new exercise. Suggestion: keep the selection until the next time something is added. Effort: small.

**16. The alarm is missing after a hard kill.** After `force-stop` the rest visibly continues, but Android no longer has an alarm registered (emulator: 2 before, 0 after). Presumably the same after restarting the phone. Cause: when loading, the alarm counts as already set (`timerEnd=rest.end`). Suggestion: leave out this assignment, then `syncTimer` sets it again. Effort: one line.

**17. Small legibility issues.** At 200 % font size the clock and the rest display touch each other, "Workouts" sticks out of its tab (emulator). The rest time after completed sets only has 2.15:1 (measured). "RIR" is not explained anywhere in the workout, friends may not know the abbreviation. Suggestion: let tabs wrap, remove `opacity:.5`, show "RIR: How many more could you have done?" the first time. Effort: small.

![Font size 130 % and 200 % in the emulator](ux-review/schriftgroesse.png)

## Not checked

- **Real phone, real training:** sweat, light, one hand. Only someone training with it can judge that.
- **TalkBack** itself. Finding 12 rests on focus and accessibility tree.
- **Bell, vibration, locked screen, call** during the rest.
- **Deleting at the right edge** against the back gesture (code only). Back from the left edge was checked.
- **Export on Android** (save dialog), import only with a self-made file of three rows.
- **Landscape** only looked at: usable, but tight with the number pad.
- **Two-finger zoom** in the large view. It was opened and swiped.
- **With the new settings** 1, 2 and 11 have to be looked at again, they touch the same places.

## The five changes with the best ratio

1. **`fit-content` for short dialogs** (4): one line, noticeable in every menu and timer.
2. **Start empty and only remove sample data** (2): protects real data and the first impression on friends.
3. **Read our own export back in** (1): only that turns the file into a backup.
4. **Search with English names, "ue" and several words** (7): the names are already available in `IMPN`.
5. **Question an implausible weight** (5): protects records and charts.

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
