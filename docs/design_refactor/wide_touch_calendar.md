# Wide touch calendar controls

2026-12-28. Desktop-width layouts previously offered 30 px month arrows and some day links as narrow as 17.4 px at 992. The shared calendar now gives arrows and linked dates a minimum size of 44 by 44 CSS pixels if any pointer reports coarse input. This includes touch laptops with a mouse. The existing archive link breakpoint stays in place. The heading moves above the two arrows when the title has less than 248 px available. This also handles the no-wrap titles in Magazin and Studio.

Only populated weeks require seven full touch tracks. A short sticky instruction accompanies the local scroll area below 344 px. White text on #374151 has a calculated contrast of 10.31 to 1. Wider touch calendars can intentionally be taller than before. Fine-pointer desktop geometry remains unchanged.

## Measurements

The in-memory QA database supplied eight synthetic posts dated December 21 through 28. Django rendered guest blog and article pairs using 6f97188 and the edited templates. Test copies forced only the coarse pointer media condition for wide touch checks. The browser did not emulate physical touch input.

| Layout | Day 21 before at 992 with fine input | Day 21 with coarse input | Local horizontal range |
| --- | --- | --- | --- |
| default | 27.8 × 29.33 | 44 × 44 | 113 |
| simple_pattern | 24.56 × 36 | 44 × 44 | 154 |
| default_right | 27.8 × 29.33 | 44 × 44 | 113 |
| classic_right | 27.8 × 29.33 | 44 × 44 | 113 |
| planine_u_magli | 17.4 × 36 | 44 × 44 | 180 |
| asfaltni_plamen | 17.46 × 34 | 44 × 44 | 180 |
| magazin | 29.33 × 28 | 44 × 44 | 103 |
| soho | 29.33 × 28 | 44 × 44 | 103 |
| stara_aleja | 31.28 × 34 | 44 × 44 | 89 |
| dark | 27.8 × 29.33 | 44 × 44 | 113 |
| simple_retro | 26 × 36 | 44 × 44 | 114 |

All dimensions are CSS pixels. Default Right used one column, Classic Right used two. The 88 ordinary pairs at 320, 390, 768 and 1440 by 900 matched for sampled day, today, weekday and arrow text fill, backing layers and fonts. Six Retro comparisons caught today's transform in motion. Remeasuring after transform returned to none gave identical region, grid, weekday and link rectangles. No sampled document, card, title, grid or child excess or linked date intersections. Default and Default Right retain their existing gradient, whose exact raster contrast remains open.

The 44 populated forced cases at 992 and 1440 had at least 44 px per target side with no overlaps or title overflow. All 11 empty November blogs at 992 kept the compact grid. The paired wide checks matched the ordinary 1440 text styles. Inspected 992 viewport crops of Planine and Magazin after scrolling. The old Dark and Retro wide touch rules are now shared. The table compares fine and coarse input, not a claim that those two lacked earlier touch support.

At 992, Tab or Shift+Tab and Enter on both arrows took each blog from December to January 2027, back to December, to November and back. All 44 URLs matched their links and focus was visible. Empty months had no local scroll excess. On Magazin, day 27 led to the same canonical article by click and Enter. Back after Enter revealed 27 at scrollLeft 102.67. After click it left focus on the body as designed but lost the horizontal scroll position. Follow up local pointer scroll retention separately without assigning keyboard focus.

33 targeted tests, 391 Django tests in 129.400 s and 26 Node tests passed with system check and migration dry run. Existing missing collected staticfiles warning. Local z/work/wide-week-{verified,navigation,measurements}.json and wide-week-{targeted,check,migrations,node,suite}.txt record routes, grouped observations and tests. Servers stopped, tabs closed and viewport reset.
