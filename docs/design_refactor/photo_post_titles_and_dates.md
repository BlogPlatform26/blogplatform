# Long post headings and dates over photographs

Compared with ff455f8 on 2026-12-29. A signed-in synthetic reader saw a liked post and a comment on a blog list and detail page. Each pair used the same route, theme and preferences at 320, 390, 768 or 1440 by 900 CSS pixels. Local read-only browser responses came from Django on an in-memory backup of the isolated QA database. Temporary users were logged out and rolled back.

## Heading containment

The fixture used a heading with an 80-character unbroken word. At 768 an intrinsic grid track could grow beyond the screen even when the heading itself reported no excess. At 1440 some words entered a neighboring column without widening the document. The shared rule now allows a break inside an oversized word only in the five post title containers. It does not change headings in article content.

| Design | Document excess at 320 / 390 / 768 / 1440 before, px | Title excess at 1440 before, px | Title width at 768 before and after, px |
| --- | --- | ---: | --- |
| Ponoćna elegancija | 0 / 0 / 586 / 390 | 937 | 1252.81 to 634.67 |
| Ružičasti vrt | 1012 / 942 / 618 / 422 | 970 | 1285.78 to 634.67 |
| Staza prema vrhovima | 0 / 0 / 264 / 63 | 590 | 936.04 to 643.33 |
| Mistično jezero | 715 / 645 / 318 / 0 | 346 | 989.06 to 643.33 |
| Jedro u suton | 0 / 0 / 305 / 0 | 404 | 614.67 to 614.67 |

The table shows factory long titles. Across 200 long-title comparisons, 120 documents and 100 title elements overflowed before, affecting 140 distinct views. All 200 passed after. The other 80 comparisons covered short factory and custom-color headings. No horizontal excess in documents or sampled components after the change, no measured date/title or like/comments overlap, one primary date per article. The 280 pairs retained sampled fonts and reaction styles. Desktop long titles intentionally wrap and move following content down. All 80 short-title reaction rectangles stayed fixed.

## Factory colors

The small date year previously had 0.72 opacity on four translucent photographic surfaces. The browser reported the photo and tint layers, so no single before ratio is assigned. Each now uses a compact opaque panel and full-opacity glyphs. The same local background protects three factory titles. The title panel fits its text, intentionally narrowing the short heading box in 24 views without changing its origin or height. These changes include desktop.

| Design | Date fill | Backing | Year ratio | Title |
| --- | --- | --- | ---: | --- |
| Ponoćna elegancija | #b8c2d8 | #090f1c | 10.711 | Existing article tint retained |
| Ružičasti vrt | #6b5056 | #fff1f4 | 6.584 | 6.584 |
| Staza prema vrhovima | #e5bc7d | #2a2119 | 8.888 | 14.186 |
| Mistično jezero | #f7c88f | #2a123e | 10.851 | 15.557 |
| Jedro u suton | #f6d0ae | #2d1f18 | 6.387 | Existing backing retained |

Ratios use rendered child fill and CSS compositing. Jedro retains the original 0.72 year opacity. The date panel follows the existing preference and live preview guards. All 160 date comparisons with changed primary ink, ribbon style, gradient effect or content background retained measured date styles. All 40 custom title comparisons retained title geometry and styling. These are preservation checks, with no universal custom contrast claim.

## Interaction and checks

Tab from the active reaction reached the comments link with visible focus and a center hit on all 20 factory detail pages. Enter brought the comments heading into view with a center hit on all 20. The existing smooth-scroll handler prevents the default fragment change. No reaction was submitted. Inspected 320 Ružičasti vrt before and after, 390 scrolled comments and 1440 Staza prema vrhovima viewports. No physical touch or raster minimum claim.

43 focused tests, 400 Django tests in 184.551 s and 31 Node tests passed. Django check and migration dry run clean. Existing collected static directory warning remains. QA tabs closed, viewport reset and servers stopped. Local evidence in z/work includes photo-dates-{before,short-before,after}.json route lists, photo-dates-comparison.json with transcribed browser results and photo-dates-{targeted,check,migrations,node,suite}.txt.
