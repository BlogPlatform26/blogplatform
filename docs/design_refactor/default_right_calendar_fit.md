# Default Right calendar containment

2026-12-27, starting from 60d77b3. The [keyboard return check](calendar_return_focus.md) found 16 px of grid excess at 320 with three dates linked. A full linked week forced the date tracks to 44 px each while the weekday strip kept shrinking. Up to three dates extended past the card and the document grew by up to 89 px.

## Fix and paired measurements

Both sidebar branches now put Default Right weekdays and dates in the same named scroll region. Below 992 px the grid needs 344 px for seven 44 px columns and six 6 px gaps. Today no longer scales past the edge here. Keyboard outlines are inset. A container query shows a horizontal scrolling hint only when the region needs it.

Guest blog and canonical post detail in each of the one- and two-column layouts, with 21–27 December linked, 900 px viewport height. Each row covers two identical blog/detail results for that layout. Units are CSS pixels.

| Columns | Width | Before document excess | Before grid excess | After region / content | After maximum weekday offset |
|---|---|---|---|---|---|
| 1 | 320 | 89 | 138 | 207 / 344 | 0 |
| 1 | 390 | 42 | 114 | 277 / 344 | 0 |
| 1 | 768 | 64 | 128 | 217 / 344 | 0 |
| 1 | 991 | 13 | 114 | 306 / 344 | 0 |
| 2 | 320 | 89 | 138 | 207 / 344 | 0 |
| 2 | 390 | 66 | 114 | 277 / 344 | 0 |
| 2 | 768 | 0 | 114 | 285 / 344 | 0 |
| 2 | 991 | 0 | 114 | 396 / 396 | 0.01 |
| Both | 1440 | 0 | 0 | 231 / 231 | 2.58 unchanged |

All 20 final states had zero excess on document, card, grid and weekday strip, no intersecting cells and no cell or label text overflow. Only the local region scrolls where needed. All active days met 44 by 44 below 992. Text fills, backgrounds including gradient layers, fonts, opacity, text and destinations matched for all 35 cells and seven weekday labels per pair. All four desktop samples matched for card, grid, strip and cell geometry. The named region is an intentional additional keyboard stop on desktop. Desktop targets remain smaller than 44 px. Today's existing scale projects about 0.70 px past the desktop region with visible overflow and 13.97 px remaining inside the card. Left, centre and right hit tests reached the date in both layouts.

## Interaction

Tab from the region through seven dates, then Shift+Tab back six times in both blog layouts at five widths. All 130 stops followed the expected order, matched focus-visible and kept page scrollX zero. All 104 phone and tablet stops were horizontally within the local region. Smooth page scrolling can still be in progress on the first frame. Inspected scrolled viewport captures at 320 and 390. Enter on day 27 at 320 reached post 320 and Back restored day 27. A 390 px click in the two-column layout reached post 327.

Repeated the earlier three-link fixture at 320, 390, 768 and 1440. Grid excess went from 16/1/1/0 to zero throughout. Enter on day 26 reached its archive. Back restored 26 and Tab reached 27. Settled centre hit tests reached 26 on all four widths.

## Verification

Nine targeted tests, 380 Django tests in 177.291 s and 25 Node tests passed. Django check and the migration dry run were clean. The existing missing staticfiles directory warning appeared in the test environment.

Local compact measurements are in z/work/default-right-fit-comparison.json and logs in z/work/default-right-fit-{targeted,check,migrations,node,suite}.txt. Tests used synthetic data. Browser GETs used an in-memory copy, fresh template servers, hidden tabs and guest access. Viewport reset, test tabs closed and port 8017 verified free. Other design states and wider journey acceptance remain open.
