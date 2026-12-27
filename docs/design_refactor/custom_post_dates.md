# Custom Simple and Studio post dates

2026-12-27. Baseline 7139f25. Saving a different body text color or post surface disabled the factory date correction, even when the author had left all date controls alone. The shared date tag now checks the card tint on Simple Pattern and Image, the day tint on Studio, and the plain surface on Retro. It tries the theme colors, then the reader color, then black or white. A small margin above 4.5 accounts for rounding the tint channels. The live preview guard stays in place. Date style, effect or either explicit date color still takes precedence.

## Browser comparison

The hidden browser showed 24 fixtures at 320, 390, 768 and 1440 by 900 px before and after the change. Alternating signed-in blog and detail responses came from Django with a synthetic in-memory database, local mail and a temporary reader. The client logged out and rolled back. The GET-only local page server was restarted between builds and stopped after use. The temporary tabs were closed and viewport overrides reset.

Minimum contrast among the visible date parts, including the Retro separators, calculated from child text fill and opacity over the composited CSS background. Pattern and Image share the same results. Gray and navy cases use body text #ecf4ff. The text-only case uses that color on the factory surface.

| Setting | Simple Pattern and Image | Simple Retro | Studio |
| --- | --- | --- | --- |
| #777777 | 1.154 → 4.820 | 1.055 → 4.690 | 1.153 → 4.690 |
| #737373 | 1.197 → 4.586 | 1.100 → 4.742 | 1.203 → 4.642 |
| #14283b | 2.568 → 11.583 | 2.546 → 13.571 | 2.784 → 12.132 |
| Text only | 2.168 → 5.670 | 2.521 → 6.485 | 2.327 → 5.576 |
| Factory control | 5.670 unchanged | 6.485 unchanged | 5.576 unchanged |
| Author day #123456 on #777777 | 1.154 unchanged | 1.055 unchanged | 2.152 unchanged |

The last row verifies preservation of authored values. These combinations remain hard to read. A separate calculation over all 256 gray surfaces on each design yielded minima above 4.57 with unchanged date settings and the pale body color.

All 96 pairs kept their relative heading, title, date and child rectangles, font sizes, weights, line heights, families and backgrounds. Document and measured local horizontal excess stayed zero. No title/date or visible date child intersections were detected. Desktop changes to text color and opacity are intentional. Tab from the unlike button reached the comments link with visible keyboard focus on all four #777777 fixtures at all four widths before and after. No action was submitted. The Studio 390 × 900 scrolled viewport was inspected visually.

## Scope and evidence

The 390 px Studio viewport also exposed pale profile counts, weekday names, regular days and archive text on the light outer surface. The sidebar still uses the saved body color independently of the post card. Follow up in designs/studio.html. Additional palettes, pointer states and the full design and journey matrix remain open.

Local evidence in z/work includes custom-date-baseline.json and custom-date-after.json for fixture metadata, custom-date-comparison.json for compact browser transcriptions, ratios and gray checks, and custom-date-{targeted,check,migrations,node,suite}.txt for the checks. All 17 targeted tests, 384 Django tests (146.459 s) and 25 Node tests passed. Django check and the migration dry run were clean. The existing staticfiles directory warning remains.
