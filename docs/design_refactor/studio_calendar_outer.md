# Studio sidebar, title and calendar

2026-12-27. Baseline 25f6af1. The [date checks](custom_post_dates.md) exposed pale calendar text on the light Studio page. The profile, calendar and archive were inheriting body text selected for a different background. The outer palette now checks the actual page, the weekday and metadata blends, the white tints on days and arrows and the archive hover color. It keeps readable choices and uses theme or high-contrast alternatives where needed. Saved preferences are unchanged. The post date calculation now shares the same sRGB tint and foreground helpers.

## Contrast in the hidden browser

Five palettes, each with a restricted or ordinary signed-in reader viewing an empty blog, a full linked week and a post detail. At 320, 390, 768 and 1440 by 900 px this gives 60 pairs. Ratios use the visible child fill, opacity and composited CSS layers. The sidebar inputs include profile name and counts, restriction note where present, section heading, month, both arrows, weekday, regular day, post day, today and archive entry or empty copy.

| Page and text | Sidebar minimum before → after | Empty blog title before → after | No posts message before → after |
| --- | --- | --- | --- |
| Light #ece7df, pale #ecf4ff | 1.076 → 4.589 | 12.275 unchanged | 1.111 → 8.085 |
| Factory | 3.796 → 4.589 | 12.275 unchanged | 8.085 unchanged |
| Dark #14283b, brown #4b4137 | 1.026 → 4.641 | 1.005 → 15.039 | 1.511 → 15.039 |
| Gray #777777 for both | 1.000 → 4.689 | 3.374 → 4.689 | 1.000 → 4.689 |
| Light #f6ffff, navy #001842 | 5.859 unchanged | 14.868 unchanged | 17.089 unchanged |

The last row's minimum is the existing white-on-brown today marker. The factory weekday improved from 3.796 to 8.085. The separate 20 title and empty-message pairs used the corrected sidebar in both builds so the earlier calendar height change does not affect that comparison. Fonts, backgrounds and title and message rectangles stayed the same. The regression tests check 256 gray surfaces independently, including arrow and day tints.

## Linked week and keyboard

A week of seven posts on 21–27 December 2026 previously had six intersecting hit areas at 320 px, up to 9.381 px of overlap per pair. All ten populated mobile fixtures at that width reproduced it. The weekday and day grids now share one named scroll region. At mobile widths a linked grid uses at least 314 px for seven 44 px controls and six gaps. Empty calendars can still shrink. A hint appears only if the linked grid needs horizontal scrolling.

| Viewport | Original grid client / scroll px | New region client / scroll px |
| --- | --- | --- |
| 320 | 244 / 252 | 244 / 314 |
| 390 | 314 / 317 | 314 / 314 |
| 768 | 676 / 676 | 676 / 676 |
| 1440 | 241 / 242 | 241 / 241 |

No intersections remained. Document, sidebar, measured child and grid excess were zero. Only the intentional inner region scrolls. Weekday centers aligned within 0.005 px. Additional dark checks at 375, 389, 391, 400, 412, 991 and 992 px confirmed that the hint disappeared when the region fit. A 320 px dark and a 390 px pale viewport were inspected with the last day focused.

On desktop, foreground and focus styles, keyboard access to the region and removal of the enlargement on today are intentional. The latter was the only measured desktop sidebar rectangle change. Arrows stay 30 × 30 and linked dates about 29.33 × 28 at 1440. Larger desktop targets remain open. On mobile the region adds vertical padding, the hint adds space when shown and the weekday and date tracks adjust together.

Tab from the previous month passed the next month, region, seven linked days and archive at all four widths. Enter on 27 opened the canonical post. Back previously left focus on the document body. It now restores the visible date and the next Tab reaches the archive. At 320, Shift+Tab initially clipped 0.333 px of day 22 because the browser rounded the horizontal scroll position. A 1 px allowance for Studio left a full pixel of clearance. The final forward and reverse checks at 320, 375 and 389 kept all 36 focused dates inside the region. The existing generic calendar scroll calculation keeps its old bounds. The archive on the pale linked blog moved down 69.729 px at 320 and 10 px at 390 and 768. Its desktop position stayed fixed.

## Limits and checks

These were signed-in Django responses rendered against an in-memory copy of the isolated synthetic database. The test client logged out and rolled back. The temporary server replayed GETs only, including a local redirect from the date link to the canonical detail snapshot. This verifies browser history and focus, without exercising a live redirect handler. All tabs closed, viewport reset and the local server stopped. The narrow screenshots are scrolled viewports. No desktop browser window or system input was used.

The compact browser measurements and fixture details are in local z/work/studio-calendar-comparison.json. The studio-sidebar-{before,after,final,edge}.json files record the fixture sets. The final logs use studio-calendar-{targeted,check,migrations,node,suite}.txt. Pointer hover and active states were not exercised. Author-form live preview, sidebar widgets, arbitrary box contents, other designs and U08 request confirmation remain separate.

All 20 targeted Django tests, 387 full Django tests (130.648 s) and 26 Node tests passed. Django check and the migration dry run were clean. The existing staticfiles directory warning remains.
