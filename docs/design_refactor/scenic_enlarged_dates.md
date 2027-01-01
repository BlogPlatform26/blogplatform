# U05 enlarged dates in three photographic designs

Compared with bc5f443. At 320 px on Nebeski mir, the year of 19 PROSINAC 2026 extended beyond the visible card at the maximum editor scale. The date measured 231.56 px in a 155.33 px header. The document had no horizontal excess. After wrapping, the date is 155.33 px wide and 93.50 px tall. The full year fits on its own row at the selected 20.4 px size.

## Published layout

Vodopad u magli, Planine u magli and Nebeski mir now allow dates above scale 100 to shrink to the available header width and wrap between date parts through 575.98 px. Through 430 px the enlarged inline styles use spaces in place of slashes so that punctuation cannot occupy a separate row. Centered month and year text and smaller inner padding keep the parts together. The article below moves when the date needs more height. A first trial left the rotated day and month bounding rectangles too close. The final inline row gap is 6 px.

On Vodopad the rotated tag gets 3 px of horizontal padding on each side through 768 px, including ordinary scales. At 768 this intentionally narrows the title by 6 px for the sampled corner tags. At 1440 the original spacing and the existing 1 px decorative excess remain. No desktop change, calendar change, preference write or live editor change.

## Hidden browser

Guest list and detail pages at 900 CSS px height. Each theme contributed ten styles at 170 and three comparison settings, a custom solid minimal inline date at 120, a corner tag at 100 and a duo ribbon at 70. This extends the [ordinary scale checks](scenic_post_dates.md). Each pair used the same route, date and settings.

| Width | Pairs | Local excess above 1 px before → after | Largest local excess before → after | Changed layout | Changed first paragraph position |
| --- | ---: | ---: | ---: | ---: | ---: |
| 320 | 78 | 46 → 0 | 80 → 0 | 50 | 40 |
| 390 | 78 | 12 → 0 | 23 → 0 | 50 | 4 |
| 768 | 78 | 2 → 0 | 2 → 0 | 4 | 0 |
| 1440 | 78 | 0 → 0 | 1 → 1 | 0 | 0 |

All 312 comparisons retained the measured fonts, child fills, opacity and background layers of visible parts. Only the slash spans disappeared, in 24 views each at 320 and 390. No final document excess or sampled text intersections above 1 px. Position tolerance 0.01 px. Eight enlarged Nebeski detail styles at 360, 361, 430, 431, 575 and 576 produced 48 further views with no document, header or date shell excess or measured collisions.

Inspected full scrolled viewports of the clipped and corrected minimal date, boxed number and tilted tag at 320 and the Planine tag at 390. Tab from the linked heading reached the body link with visible 2 px outline in five final detail samples across the four widths. The synthetic browser did not submit forms.

## Verification

Django served GET snapshots from an in-memory backup of the isolated QA database. Each build used a freshly started server with logout and rollback before serving. Stopped the servers, closed hidden tabs and restored the viewport. Local z/work evidence uses the large-bc5f443- prefix with before.json, trial.json, after.json, comparison.json (transcribed browser aggregates), targeted, check, migrations, node and suite logs.

Passed 22 targeted tests, 442 Django tests in 224.202 seconds and 44 Node tests. System check and migration dry run clean. Existing missing collected staticfiles directory warning.
