# Visitor maps and keyboard access to statistics

2027-01-01. U05 and U08 against a5face3. These checks extend the [published counter comparisons](published_visitor_counters.md) to the owner link and the case where a map library is unavailable.

## Four-width comparison

The hidden browser used 320, 390, 768 and 1440 by 900 CSS px. Guest and owner pages came from fresh Django renders in memory. The owner was logged out and data rolled back before serving read-only pages. Tracking, geolocation, form submissions and external map scripts were disabled. This models a blocked library. The normal Leaflet and globe scenes were not rendered.

| Owner view | Width of link in px | Height before in px | Height after in px | Text contrast |
| --- | ---: | ---: | ---: | ---: |
| Default, sidebar map | 198.70 | 19.50 | 48 | 10.963 |
| Iznad oblaka, sidebar globe | 167.07 except 122.02 at 768 | 20.79 except 41.58 at 768 | 48 | 6.863 |
| Dark, full-width map | 198.70 | 19.50 | 48 | 18.883 |
| Asfaltni plamen, sidebar globe | 198.70 | 19.50 | 48 | 10.136 |

The 16 comparisons covered 480 pre-existing widget elements. Computed fonts, child fills, background colors, background images and opacity matched. The 216 changed rectangles include hidden canvases, the taller link and vertical shifts. No document or local horizontal excess, adjacent sibling overlap above 1 px or change to link width. All four 1440 pointer hovers hit and retained the recorded fill. The new message uses #334155 on #f1f5fb (9.464 to 1) including Asfaltni where the theme's small text rule initially won. Inspected crops of the focused tablet link and the dark photo sidebar.

When a renderer is missing, a short message replaces the blank map area. The message distinguishes a missing renderer with stored points from an empty list. A refresh with a loaded library shows the original card and calls the existing renderer. The two JavaScript tests simulate those transitions with stub renderers. Functioning maps retain their original sizes and zero-point rendering paths. The taller target, focus changes and missing-library fallback apply to desktop intentionally.

## Keyboard and access

A rapid Shift+Tab then Tab could leave the focused link below the window. Iznad oblaka at 390 settled at y=1084.01 to 1104.80 before and 732.21 to 780.21 after. The initial repair still clipped Default at 768 because the generic box rule took precedence. With the scoped margin, that target settled at 823.75 to 871.75. All 16 final focus checks had a visible outline, a center hit and the entire target inside the viewport.

Enter opened the country breakdown on each width, using Dark at 320, Iznad at 390, Default at 768 and Asfaltni at 1440. The destination formerly left focus on the document body in the 320 check. It now focuses the named region without adding a Tab stop. Heading tops were 457.66, 457.27, 553.01 and 671.79 px. No horizontal excess in the document or region. All four 320 guest widgets displayed the empty message and zero links. Django also checked the signed-in non-owner case.

## Checks

20 targeted and 430 full Django tests passed (146.648 s full run), with 44 Node tests, system check and migration dry run green. Local evidence in z/work uses map-a5face3- for the before, after, verify and final route manifests, comparison.json (transcribed browser aggregates), targeted, check, migrations, node and suite logs. The QA tabs closed, viewport reset and server stopped. External map tiles, physical touch, real locations and other themes remain outside these results.
