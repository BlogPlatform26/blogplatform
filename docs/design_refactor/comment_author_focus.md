# Focus and color of author links in comments

2026-12-29 against 52c5e1f. A long plain name broke into separate inline link fragments. The center of their combined rectangle fell between lines on 20 of 28 keyboard paths. On Jedro at 390 the Premium link reported a height of 20.67 px while its name occupied 97.25 px. The browser could scroll the last line to the bottom of the viewport, leaving no room for an outline.

## Keyboard and layout

The author link now fills its own name block, including spaces between lines. It gets 8 px vertical scroll margin and the existing shared two-color focus treatment. The crown stays within the link instead of sitting above the first line. Desktop hit areas, focus and crown position change intentionally.

At 320, 390, 768 and 1440 by 900 CSS px the signed-in reader tabbed from Delete through their own name, a mention, a Premium name and another mention on seven detail pages with #345678 body ink. No activation of Delete or submission. All 112 stops per build reached focus-visible. The ordinary name previously had less than 5 px clearance on 11 paths. Afterward all 112 centers hit the focused link or its child with at least 6.32 px clearance. Four 390 paths were read again after scroll settling because initial samples caught movement. Inspected 320 Ponoćna and 390 Jedro before, and the repaired 320 and 390 focus viewports.

Compared 140 long-name pairs. Each theme contributed factory and custom body ink on list and detail, plus #777777 article backgrounds on detail. The 78-character reader and 102-character Premium author appeared with two long mentions. An additional 24 detail pairs used short names on Default, Simple Pattern, Dark, Magazin, Studio and Iznad oblaka. No measured document or sampled local excess, name and time collisions or shifts in card, time, body, mention, Premium text or reaction geometry. Sampled font sizes matched. The Premium link gained up to 100.90 px of height and the crown moved down at most 5.60 px. The short control cases retained measured paint.

## Custom article colors

The previous factory check in the Premium helper was too broad. It restored the generic purple and yellow gradient on changing article colors, even though six templates always paint opaque comment cards. This supersedes the earlier custom cases in [populated photo comments](photo_populated_comments.md). Saved colors, article styling and conditional heading or notice guards remain unchanged. The fixed cards now use the same legible Premium gradient as their factory versions. All 72 custom name gradients changed as intended, including desktop. Jedro retained its solid blue fill.

| Theme | Card | Old weakest stop | New lower bound | Crown |
| --- | --- | ---: | ---: | ---: |
| Ponoćna elegancija | #090f1c | 3.678 | 14.785 | 16.377 |
| Ružičasti vrt | #fff1f4 | 1.304 | 6.149 | 6.149 |
| Staza prema vrhovima | #2a2119 | 3.033 | 12.191 | 13.505 |
| Mistično jezero | #2a123e | 3.215 | 12.925 | 14.317 |
| Stara aleja | #251d18 | 3.182 | 12.791 | 14.170 |
| Nebeska klasika | #f8f5ee | 1.314 | 6.197 | 6.197 |

Computed from child text fill, background clipping and gradient stops, SVG fill and actual card backgrounds. The sRGB bounds use #f1e2ac channel minima on dark cards and the brightest stop #835000 on light cards. Rendered pixel sampling remains separate.

Django rendered GET snapshots from an in-memory backup of the synthetic database with locmem mail, then signed out and rolled back. The server was restarted after edits. Short controls loaded the original templates from Git in memory. Forms could not submit. Closed the hidden tabs, reset the viewport and verified port 8017 free. The local z/work evidence includes comment-names-{before,after,comparison}.json with transcribed browser aggregates and comment-names-final-{targeted,check,migrations,node,suite}.txt. Passed 29 targeted and 408 full Django tests (178.784 s full), 36 Node tests, system and migration checks. Django still warns about the missing collected static directory.
