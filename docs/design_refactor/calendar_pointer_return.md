# Return to a calendar date after a click

2026-12-28. The [wide touch check](wide_touch_calendar.md) exposed a lost local horizontal position after a click. The earlier [keyboard return](calendar_return_focus.md) deliberately restored focus for keyboard users only. This change keeps that distinction.

A same-tab pointer click in a calendar now records the horizontal offset, including zero, with the existing source and destination on the current history entry. Back consumes the marker. It restores the offset if needed and only asks the browser to reveal a date outside the visible area. A second check on the next frame accommodates late browser scroll restoration. It leaves focus alone. The visible bounds allow half a CSS pixel for fractional scroll rounding. The same behavior applies on desktop. No layout or style changed.

## Browser evidence

Calendar posts on December 21 through 28, same in-memory synthetic guest pages and GET-only canonical redirects as the wide touch check. Compared c763237 and the final template. From 26, Tab brought 27 into view before a browser click. Back previously reset all 15 scrolled views to zero. The table shows the measured horizontal position at click and after the fix on return, in CSS pixels.

| Theme | 320 | 390 | 768 | 1440 | 992 coarse | 1440 coarse |
| --- | --- | --- | --- | --- | --- | --- |
| default | 116.67 | 46.67 | 0 | 0 | 113.33 | 113.33 |
| planine_u_magli | 152.67 | 82.67 | 0 | 0 | 180 | 121.33 |
| magazin | 46 | 0 | 0 | 0 | 102.67 | 102.67 |
| stara_aleja | 96.67 | 26.67 | 0 | 0 | 88.67 | 88.67 |

All widths used a 900 px height. Coarse cases used a test-only media predicate replacement, not a physical touchscreen. The same article opened in all 24 pairs. The center of day 27 was reachable in 8 prior returns and all 24 final returns. Focus stayed on body after click. Eight additional Enter and Back checks at 390 and 1440 restored keyboard focus to 27 and hit the correct center.

Magazin at 390 also needed vertical recovery. A repeat on the horizontal-only draft returned at scrollY 820 with the calendar 429.625 px above the viewport. The final 390 viewport showed the entire calendar at y 302.375 with scrollY 88. Inspected the scrolled phone viewport. No document, card, grid or day excess and no linked date intersections in the final checks. Initial region, grid and day rectangles differed by at most 0.00025 px. Day fill, background color and image, sampled parent color, font size, family and weight matched.

Node coverage includes cached navigation, competing focus, unavailable or unrelated history, modified clicks, reload, stale links, a narrower region and vertical recovery. Local z/work/pointer-back-{paired,final,measurements}.json holds routes and grouped observations. See pointer-final-{targeted,check,migrations,node,suite}.txt for checks. Hidden tabs closed, viewport reset and QA servers stopped.

Six targeted tests, 391 Django tests in 148.175 s and 31 Node tests passed with system check and migration dry run. Existing missing collected staticfiles warning. Other designs, custom surfaces and physical touch remain outside this check.
