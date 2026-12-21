# Factory post dates and narrow titles

2026-12-21, compared with da70dab. A 103 px word in a title could reach into the date even when the two layout rectangles did not intersect. At 320 the title had only 63.5 px in Simple Pattern. In seven shared layouts the title now has a 9 rem flex basis on phones, the date can move to the next line, and long words can break. Studio and Magazin already stack their headings on narrow screens.

## Measured date contrast

Hidden browser at 320, 390, 768 and 1440 by 900 px. Signed-in reader, unliked detail and liked blog list. Each row gives the lowest calculated contrast among day, month, year and visible separators using the actual child fill, opacity and composited CSS backing. The Simple cards have a 12% tint. Boxed days have a 10% tint.

| Factory design | Before | After | Title excess at 320 before |
| --- | ---: | ---: | ---: |
| Classic and Classic Plus | 1.653 | 5.344 | 5 and 1 px |
| Dark and Dark Plus | 2.672 | 5.342 | 13 and 9 px |
| Simple Pattern and Simple Image | 2.168 | 5.670 | 38 px |
| Simple Retro | 2.521 | 6.485 | 40 px |
| Studio | 2.327 | 5.576 | 0 |
| Magazin | 2.444 | 6.379 | 0 |

All 72 final samples had zero measured document and local excess, and no title/date, date-child or action intersections. The initial local excess affected 14 pairs. On Simple Pattern at 320 the title now uses 185.33 px, with the date below. The inspected scrolled phone viewport showed the complete title and date, plus focus on Comments. At 390 seven layouts regain 16 px by dropping the redundant date margin while retaining the flex gap. The other two retain their existing positions.

**Intentional desktop changes.** Date text and opacity change on desktop too. Card tints, borders and saved palettes are left in place. Measured fonts and background layers matched. At 768 and 1440 the sampled rectangles matched within 0.001 px. An unbroken title may gain height at any width. Sixteen extra detail checks with a 78-letter word across Classic, Dark Plus, Simple Pattern and Simple Retro showed no sampled heading overflow or date collision.

## Interaction and limits

With initial focus on Unlike, Tab reached Comments and Open post with a visible blue outline on Classic Plus 320, Dark 390, Simple Retro 768 and Magazin 1440. No form submissions. The date rule checks the factory style, effect, both date colors, content surface and body color. Regression tests exercise each exception and both routes with a custom Simple Pattern surface. The earlier guard based on inline body variables also excluded public pages. The final selector checks for the live editor's preview stylesheet. Live editor interactions and browsers lacking CSS :has remain unverified.

GET snapshots came from a read-only synthetic database copied into memory with locmem mail, no external writes, rolled-back transactions and client logout. Servers restarted after edits and stopped at the end. Hidden tab closed and viewport reset. Four targeted tests, 357 Django in 147.455 s and 19 Node tests passed. Django check and migration dry run clean. Existing missing collected staticfiles warning. Local z/work/core-post-dates- evidence includes before, after (intermediate), verified and comparison JSON plus targeted, check, migrations, node and suite logs.

## Separate calendar finding

In Simple Pattern and Simple Image details, linked day 21 (today) overlaps 22 horizontally by 3.93 px at 320 and 9.83 px at 768. Its transformed width was 45.76 px in grids of 201.33 and 116.85 px. Check the tablet sidebar and calendar together. The same selector did not match Studio and Magazin. This is separate from the corrected date beside the title.
