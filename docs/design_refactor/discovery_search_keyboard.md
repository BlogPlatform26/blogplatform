# U01 guest search and premium cards

2026-12-20, baseline 466c466. Paired checks used the actual home and search views, a hidden browser at 900 CSS px height and a fresh in-memory snapshot of the isolated QA database. The test author of posts 221 to 228 had premium enabled only in memory. The guest server allowed GET for these two routes and static assets. No login, persistent fixture change or upload was required.

## Header layout

| CSS width | 320 | 390 | 576 | 640 | 768 | 1440 |
|---|---:|---:|---:|---:|---:|---:|
| Closed height, both | 98.19 | 98.19 | 54.19 | 54.19 | 54.19 | 54.19 |
| Open height before | 142.19 | 142.19 | 85.52 | 85.52 | 61.52 | 61.52 |
| Open height after | 142.19 | 142.19 | 78.19 | 78.19 | 54.19 | 54.19 |
| Field width before | 237.67 | 307.67 | 320 | 320 | 320 | 320 |
| Field width after | 237.67 | 307.67 | 289.67 | 289.67 | 289.67 | 289.67 |

The 100% field used to push Submit below the input above the phone breakpoint. The Bootstrap group now keeps the two controls on one line. The one-pixel shared border remains, and each control receives its own centre hit. The account links still wrap to another row at 576 and 640. Document, navbar, container, field and submit horizontal excess measured zero. The closed header retained the sampled rectangles, fills, backgrounds and fonts. Open phone geometry also matched.

Intentional tablet and desktop change. Submit takes its share of the existing 320 px group. Opening search no longer moves the header at 768 and 1440. The input and submit keep 14 px text, #212529 on white and #f8f9fa on the dark navbar respectively. The toggle was sampled mid-transition, so its transient background alpha is excluded from the comparison. Viewport crops inspected at 1440 and 320 showed the joined controls.

## Keyboard and destinations

- Tab from Logo reached Pretraga. Enter focused Pojam za pretragu when the collapse finished. Tab reached Pretraži. All three controls now have explicit accessible names. The focused field gained an inset #084298 outline, measured at 2.67 CSS px on white.
- Escape from Submit previously left focus on the document body on all six widths. It now returns to Pretraga. On the four standard widths, Escape from the populated field also returned to Pretraga and reopening preserved the query. At 320, Escape on Prijava kept focus there.
- Before and after at 320, 390, 768 and 1440, the query qa102y survived Tab and Enter through Postovi, Korisnici and Tagovi. The result for the populated tag opened all matching posts with five on page one. Final submissions used the field at 320 and 768 and the button at 390 and 1440. The scope links were 48 px high with visible focus and zero local horizontal excess.
- The baseline featured feed at the same four widths used Tab from Svi postovi to post 221 and its tag. Enter selected the tag. A separate Tab from Svi postovi reached Makni sve filtre and Enter restored the unfiltered featured feed. The tag and clear controls had a 2.67 px purple outline and 48 px height. The title and tag were separated by at least 6.58 px.

## Premium background calculation

For the first featured card, the browser reported transparent title fill with text clipping, the normal three gradient stops, a transparent body and three corner gradients over translucent cream at all four widths. The time and tag used #514951. The card had zero horizontal excess.

The local verifier checks the source constants and models legacy premultiplied sRGB gradients over black, the darkest possible sRGB backdrop. For normalized coordinates x and y, let t be the squared width divided by the squared diagonal. Divide each axis x, y and t into 64 intervals. In each of the 262144 cells do the following.

1. Bound the 135 degree gradient progress above using the largest x and y and the larger result at the two t endpoints. The weight on x is sqrt(t) divided by the sum of sqrt(t) and sqrt(1 - t).
2. For each corner, bound squared radial distance below using the nearest horizontal and vertical offsets and the smaller endpoint value of t dx² + (1 - t) dy². This gives an upper bound on alpha. Composite gold, pink and purple in that order. For each channel keep the smaller of the previous lower bound and its value at maximum alpha.
3. Minimize relative luminance across the bounded cells. The resulting lower bound exceeds 0.66913. The maximum title luminance lies at a stop because sRGB linearization is convex along each segment. Conservative contrast ratios rounded down are 4.561 to 1 for normal titles, 6.241 for the declared hover palette and 5.939 for the measured metadata color.

The calculation covers the specified CSS layers inside the masked border. Native pointer hover, rasterized glyphs, custom overrides and other roles remain separate. The title palette is unchanged.

## Checks and artifacts

Django check and migration dry run passed. All 317 Django tests passed in 150.399 seconds, with a warning about the missing staticfiles collection directory. All 12 Node tests passed. Local z/work evidence includes u01-navbar-comparison.json, u01-navbar-{check,migrations,node,suite}.txt and u01-premium-bounds.py and .json. Temporary tabs closed, viewport reset and QA servers stopped.
