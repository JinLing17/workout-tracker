# Design review: what the interface can do better

State of the review: 2026-12-29, `prototype/index.html` on `main` (0f7b6f0). **All 15 suggestions have been implemented since 2026-12-29**, see [Implementation](#implementation). Findings and numbers below describe the state before, the pictures show before ("vorher") and now ("jetzt"). Usability, data safety and accessibility were the subject of the [UX review](ux-review.md), this one is about design.

Basis: 13 studies read selectively in full text, 11 more only as an abstract, 18 award-winning apps looked at, 30 views of the app captured and measured in light and dark.

## In short

The craft is right: all visible texts meet the minimum contrast, the figure is distinctive, the set table is clear. What is missing is **hierarchy**. Almost everything on a page is equally loud, and the personal part (your week, your record) sits below administration and explanations. The award-winning apps do it the other way round: one main thing per screen, interpreted in words, the rest quieter.

| No. | Suggestion | Effect | Size | Touches a decision? |
|---|---|---|---|---|
| 1 | Training page starts with your week instead of templates | large | medium | yes, order of the training page |
| 2 | Summary: first the success, then the buttons | large | small | no |
| 3 | Type hierarchy, 7 instead of 21 sizes | large | medium | no |
| 4 | Make secondary buttons visible | medium | small | no |
| 5 | Dark design: separate the surfaces | medium | small | no |
| 6 | History: bars from zero, round axis, fewer switches | medium | medium | no |
| 7 | Running workout: rest time 3 times instead of 7 | medium | small | yes, rest as in Strong |
| 8 | Bottom bar with icon and word | medium | small | no |
| 9 | Exercise: images as a strip, records further up | medium | small | no, the order stays |
| 10 | Enlarge touch targets that are too small | medium | small | no |
| 11 | Show gaps in the muscles instead of listing them | medium | medium | no |
| 12 | Explanations only while something is empty | small | small | no |
| 13 | Accent color only for what responds | small | small | no |
| 14 | One grid, three radii | small | medium | no |
| 15 | Dark red bars in the dark design | small | small | no, the color stays |

Size: small = a few lines, mostly CSS. Medium = changing the structure of a view.

The pictures below are captures of the app with sample data: on the left the state of the review, on the right the implemented one.

## Implementation

What applies now is in the [decisions](decisions.md#design). Measured again in the browser at a width of 375 px:

| | before | now |
|---|---|---|
| "Last 7 days" starts at | 776 px | 84 px |
| Length of the training page | 5.4 screens | 2.4 |
| Records in the exercise start at | 638 px | 351 px |
| Font sizes | 21 | 8 |
| "3:00" in the running workout | 7 times | 3 times |

Different from the suggestion:

- **3:** An eighth size (40 px), only for the record after the workout.
- **6:** The gray bars are darker than in the draft, which only had 2.0 : 1 on white. Now 3.46 light and 4.06 dark. Three switches remain, but the period is now below the chart and looks different from the section.
- **7:** Replaced shortly afterwards: the remaining rest is now in a fixed bar at the bottom instead of between the sets and next to the clock. The picture still shows the state before that.
- **9:** In the strip the fourth image sat higher when its caption needed two lines. Now all are at the same height, measured for all exercises with step images, as a strip and large.
- **10:** Separate fields for left and right are 44 × 48, the table has no more width. At a width of 320 px they are 37 px wide.
- **14:** Within small components there are still distances such as 4, 6 and 12 px. How many left edges the history has now was not counted again.

## The suggestions

### 1. Training page starts with your week

![Training page before and now](design-review/training.jpg)

**Finding.** First come the start button, an explanation, four templates, another explanation and plans. "Last 7 days" starts at 776 px, 755 px are visible: without scrolling the start page says nothing about you. Below follow the same large cards as in the history, the page is 5.4 screens long.

**Suggestion.** One main card with an interpreting sentence, six bars per muscle group, a larger figure and the start button. Then templates and plans as a compact list, "Previous" as short rows. With an active plan its next workout is in the main card, the week below.

**Why.** Over 70 % of the glances at a fitness tracker last only about 5 seconds [11]. Bars can be compared in about a quarter of a second [6]. Displays with one highlighted point were rated better than ones that were merely tidied up [7]. Gentler Streak also interprets the day in one sentence. "Time for" instead of "Falling short", because feedback about obstacles was felt to be more judgmental than feedback about successes [13].

**Decision needed.** The last ten workouts below the start button and at most four templates directly on the page are settled. Both can stay, only order and size change.

### 2. Summary: first the success

![Summary before and now](design-review/zusammenfassung.jpg)

**Finding.** "Workout complete" is a small title line. Between numbers and record there are four administrative buttons, the record only starts at 467 px.

**Suggestion.** The record becomes the largest element (at 179 px in the draft), then numbers and figure. Note and template follow after the figure, repeat and edit move into a menu. Without a record the name with the three numbers takes the lead. Opened from the history the buttons may stay at the top, there you rather want to do something.

**Why.** Duolingo, Any Distance and (Not Boring) Habits make the finish the strongest moment. Strava shows a strength workout as a large body figure with four numbers below. It works calmly too: we already have gold, and it only stands for records.

### 3. Type hierarchy

**Finding.**
- Sections ("Previous", 19 px, 600) are smaller and lighter than the card titles below (20 px, 700). The structure is upside down.
- 21 different font sizes, many of them hardly distinguishable: 12 / 12.4 / 12.5 / 13 and 19 / 20 / 21 / 22 / 23 / 24 / 25 / 26.
- Small type is below the reading limit. 12.5 px give an x-height of about 1.0 mm. Fluent reading needs about 1.05 mm at 30 cm and 1.4 mm at 40 cm distance [8] (calculated with 160 px per inch). Axes in the chart are even smaller with a calculated 10.9 px.

**Suggestion.** Seven fixed sizes as variables:

| Size | For |
|---|---|
| 13 | Labels, axes |
| 14 | Secondary text |
| 16 | Text, buttons, fields |
| 18, semibold | Card title, exercise name |
| 22, bold | Sections, key figures |
| 28, bold | Page title, main value |
| 60 | Timer |

**Why.** Consistent, careful execution is one of the four aspects by which people judge design [3]. Many groups of text increase perceived complexity, and high complexity clearly lowers appeal [2].

### 4. Make secondary buttons visible

**Finding.** "Start" and "All ready-made templates" stand out from the background with 1.06 : 1 in the light design, so hardly at all.

**Suggestion.** `.sec` on the page gets the card color and a thin line. The app already uses the card color in three places ("Finish", "Show more", "Muscles over time"), it is only missing everywhere else.

**Why.** On pages with weak signifiers users needed 22 % more time [NN/g](https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty).

### 5. Dark design: separate the surfaces

![Training page dark before and now](design-review/training-dunkel.jpg)

**Finding.** Card and background are at 1.07 : 1, in the light design at 1.17. Cards blur into the page. The selected tab is darker than its bar and looks pressed in instead of selected.

**Suggestion.** Three clear steps:

| Variable | before | now |
|---|---|---|
| `--page` | `#090b0c` | `#0c0f10` |
| `--card` | `#111415` | `#1a2022` |
| `--soft` | `#1b2022` | `#283033` |
| selected tab | `#111415` | `#465256` |
| card to page | 1.07 | 1.17 |
| tab to bar | 1.12, darker | 1.67, lighter |

All texts still meet the minimum contrast (102 captures of the implemented app checked, light and dark).

**Why.** A common region is one of the principles by which we see things as belonging together [4]. That only works if the region can be recognized.

### 6. History: a more honest and calmer chart

![History before and now](design-review/verlauf.jpg)

**Finding.**
- The filled area does not start at zero. 5,373 kg are about 7.7 times as high as 4,012 kg, in fact they are 1.3 times as much.
- Axis values are odd ("4.012,5"), and **the first digit is cut off on the left**. That is a real bug.
- Three switches lie on top of each other, two look the same and mean different things (section, period).
- "Ø 4.958 kg" leaves open what it is the average of.

**Suggestion.** Bars from zero with round values, the selected bar in the accent color, the rest gray. The measure as a heading, the period quietly below, plus "Average per workout". Body weight stays a line, but without an area, because zero would make no sense as a baseline there.

**Why.** Position and length on a common baseline are read most accurately [5]. An emphasized bar makes the message clearer [7].

### 7. Running workout: rest time not seven times

![Running workout before and now](design-review/live-dunkel.jpg)

**Finding.** With a rest running, "3:00" is on the screen seven times: at the top, per exercise, between the sets and in the bar. Plus 46 controls and 52 texts. It is the fullest view, and people use it exhausted and on the side.

**Suggestion.** The lines stay but lose the number, because it is already next to the exercise name. The remaining time at the top only appears when the bar has been scrolled out of view. Three places remain, and the next exercise moves up.

**Why.** High complexity lowers the impression most [1] [2].

**Decision needed.** The line with the time was deliberately modeled on Strong. One exception would make sense: if a set has a rest different from the one set, the number should stay.

### 8. Bottom bar with icon and word

**Finding.** The bar consists of text only. Of the award winners with a bar, six have icon and word: Gentler Streak, Headspace, Strava, SmartGym, Crouton, Tide Guide.

**Suggestion.** Dumbbell, bars, list above the words, 62 instead of 56 px high. Visible in all pictures.

**Why.** An icon with a label was rated easiest, an icon alone worst at first (Wiedenbeck 1999, only the abstract read). Familiar things also appeal faster [1].

### 9. Exercise: records further up

![Exercise before and now](design-review/uebung.jpg)

**Finding.** "Overview" and "How to" show the same four large images. Records start at 638 px.

**Suggestion.** A narrow strip in the overview, tapping opens the large view as before. Records move up to 365 px. The images stay large under "How to". Tabs and order stay as decided.

**Catch.** On first contact with an exercise large images are more useful. A good rule: large as long as there are no values of your own, then as a strip.

### 10. Touch targets

**Finding.** Below 44 px are: ⋮ (40 × 44), "Info" (35 × 44), running rest (335 × 36), decimal key (42 × 52), muscle buttons (38 high), left/right fields (43 × 42).

**Suggestion.** At least 48 × 48 for everything you hit during the workout, otherwise 44. For ⋮ and "Info" an invisible margin is enough. For the rest `min-height` will do.

**Why.** 9.2 to 9.6 mm are recommended for the thumb [10], which is about 58 to 60 px by calculation. While walking the error rate rose by 23 %, larger targets almost made up for it, larger text did not [9]. So 48 px are a compromise, not an ideal.

### 11. Muscles: show gaps

**Finding.** "Falling short: Upper chest, … and 9 more" is a list you have to read. In the monthly view by volume almost the whole figure is the same orange. "Nothing" and "very little" hardly differ (color difference 8, the other steps 32 to 41).

**Suggestion.** Bars per group as in suggestion 1 with a mark at 5 sets. Show missing muscles on the large figure with an outline instead of color. The color scale itself stays: it is ordered and distinguishable even with color vision deficiency (calculated), and the slight tint for little work was decided that way.

### 12 to 15. Finishing touches

- **12 Explanations.** The paragraphs below "Templates" and "Plans" are always there, even after 50 workouts. Only show them while there is nothing of your own.
- **13 Accent color.** Turquoise means "tappable" or "selected", but also colors "3×" in the cards, "A" for warm-up sets and step numbers. Make these gray.
- **14 Grid and radii.** In the history elements start at eleven different left edges, nine radii are in use. Goal: 8 / 16 / 24 px and radii 8 / 12 / 16, plus round. In addition "3 Monate" touches "Monat" in the muscle switch, "Quartal" would be shorter.
- **15 Dark red bars.** In the dark design they have 1.72 : 1 to their track. The red only reaches 2.77 even on black. So only a light track helps (`#c9d1d3`: 4.89). Orange loses there (1.91), hence rated low: the value is next to it anyway.

## What should stay as it is

- Text contrast: no violations in 60 captures. The checker found three deliberately built-in errors.
- The figure and the consistent exercise images. No other part is as distinctive.
- Set table, large number pad, digits of equal width, dialogs from below.
- Gold only for records, one accent color, a calm tone.

## What the studies say

Read selectively in full text, meaning the sections on method and result, not from beginning to end:

| No. | Study | Result | Suggestion |
|---|---|---|---|
| 1 | [Tuch et al. 2012][p1] | Complexity and familiarity shape the judgment after only 50 ms. Simple and familiar wins | 7, 8 |
| 2 | [Reinecke et al. 2013][p2] | 548 people, 450 pages: colorfulness, complexity and person explain 48 % of the appeal after 500 ms | 3, 7 |
| 3 | [Moshagen & Thielsch 2010][p3] | Four aspects of aesthetics: simplicity, diversity, colorfulness, craftsmanship | 3, 14 |
| 4 | [Wagemans et al. 2012][p4] | Proximity and common region group things, proximity falls off strongly with distance | 5, 14 |
| 5 | [Heer & Bostock 2010][p5] | Position and length are read more accurately than angle and area | 6 |
| 6 | [Blascheck et al. 2018][p6] | At a glance: bar and ring under 0.3 s, round bars over 1.5 s | 1, 11 |
| 7 | [Ajani et al. 2021][p7] | Tidying up helps, emphasizing helps more (24 people) | 1, 6 |
| 8 | [Legge & Bigelow 2011][p8] | Below an x-height of about 0.2° reading gets slower | 3 |
| 9 | [Schildbach & Rukzio 2010][p9] | While walking 31 % slower, 23 % more errors. Larger targets help (16 people) | 10 |
| 10 | [Parhi et al. 2006][p10] | Thumb targets 9.2 to 9.6 mm, for right thumbs the left corners at the top and bottom are the least comfortable | 10 |
| 11 | [Gouveia et al. 2015][p11] | Over 70 % of the use are glances of about 5 s | 1 |
| 12 | [Epstein et al. 2015][p12] | Breaks in tracking are normal, returning is part of the design | 1 |
| 13 | [Epstein et al. 2016][p13] | 141 people who had stopped: looking at successes was received better than looking at obstacles, with little data rather summaries | 1 |

Only the abstract or a secondary source seen, therefore never the sole support: Tractinsky et al. 2000, Lavie & Tractinsky 2004, Rosenholtz et al. 2007, Miniukovich & De Angeli 2015, Strobelt et al. 2016, Wiedenbeck 1999, Healey & Enns 2012, Crameri et al. 2020, Piepenbrock et al. 2014, Gouveia et al. 2016. No results were accessible for Dobres et al. 2016.

## What the award winners do

Judged by up to six current store pictures per app, not by using them. Store pictures are advertising and can be newer than the version that won.

| App | Award | What can be carried over |
|---|---|---|
| [Gentler Streak][a1] | Apple Design Award 2024 | One sentence interprets the state, one main graphic |
| [Tide Guide][a2] | Apple Design Award 2026 | The tide curve is the screen |
| [Moonlitt][a3] | Apple Design Award 2026 | The object itself is the main thing |
| [Watch Duty][a4] | Apple Design Award 2025 | Map first, details in layers |
| [CapWords][a5] | Apple Design Award 2025 | One object per screen |
| [Crouton][a6] | Apple Design Award 2024 | Color with a fixed meaning (time) |
| [Bears Gratitude][a7] | Apple Design Award 2024 | Own drawings as character |
| [Flighty][a8] | Apple Design Award 2023 | Green on time, red late, otherwise neutral |
| [Any Distance][a9] | Apple Design Award 2023 | Large numbers, medals as a finish |
| [Headspace][a10] | Apple Design Award 2023 | Bar with icon and word |
| [Duolingo][a11] | Apple Design Award 2023 | One big moment of success |
| [Slopes][a12] | Apple Design Award 2022 | Key figure large, unit small, name below |
| [(Not Boring) Habits][a13] | Apple Design Award 2022 | Progress as a path to the summit |
| [Halide][a14] | Apple Design Award 2022 | Picture first, controls at the edge |
| [CARROT Weather][a15] | Apple Design Award 2021 | One large number, a sentence below |
| [SmartGym][a16] | App Store Award 2023 | Direct comparison: training with an icon bar |
| [Strava][a17] | App Store Award 2025 | Strength training: large body figure, four numbers below |
| [Tiimo][a18] | App Store Award 2025 | Running task: one ring, one picture, one number |

Design Awards looked up on Apple's pages ([2021][w21], [2022][w22], [2023][w23], [2024][w24], [2025][w25], [2026][w26]). The three App Store Awards are confirmed only through search hits on Apple's newsroom.

## Limits

- Captures from Edge at 375 × 812 with sample data. **Not checked on a real phone**, nor in the sun or in the gym.
- None of it was tested with users. That it appeals more is a reasoned assumption.
- Studies 1, 2 and 3 examined websites, 7 and 5 general charts. Applying them to a training app is my conclusion.
- Millimeters are calculated with 160 px per inch, not measured on the device.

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
