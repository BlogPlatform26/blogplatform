# Default guest keyboard traversal

On 2026-12-28 at 6fcdda0, fixture 2680 still used the default template without saved preferences or a legacy customization entry. The blog, post 272 and October archive were served from anonymous Django GET responses on an in-memory copy of the isolated QA database. The local replay allowed GET only. No account, preference or post was changed.

## Sequential focus

| Route | Stops per viewport | Four widths combined |
| --- | ---: | ---: |
| Blog, first page | 40 | 160 |
| Published detail | 30 | 120 |
| October archive, first page | 48 | 192 |

In the hidden browser at 320, 390, 768 and 1440 by 900 CSS px, Tab reached all 472 expected stops in order from logo through footer. Each matched focus-visible and a point in the focused element was reachable. There was no document or control horizontal excess except the intentional inner calendar scroller. The search button uses a light fill on the dark navigation background when focused. The guest login link had a visible two-tone browser outline in the inspected 390 px viewport. These measurements do not establish numeric focus indicator contrast for every link.

An early sample during smooth scrolling missed controls moving into view. Final passes began from the top after returning Home between routes, with position checks for apparent misses. At 320 the wrapped author link had a gap between its lines. Each line's center hit the link even though the bounding rectangle midpoint did not.

## Enter and return

- On all four widths Enter on the monthly archive reached October 2026 with eight entries. Enter on day 29 reached post 272 through the canonical redirect. Back restored visible focus to 29 and Tab continued to the archive link.
- Enter on the detail comments link revealed the comments section at y 0.21, 0.58, -0.17 and 362.61 in width order. The next Tab reached the comment author at all widths.
- Inspected date crops and a 390 px viewport excerpt. The day and month used transparent fill with the 135 degree gradient from #7a2cff to #755600 over white. Narrow incomplete crops were rejected. JPEG capture does not establish exact raster contrast. Retain the [factory color checks](default_date_contrast.md) separately.

The browser tab was closed, viewport reset and server stopped. See z/work/factory-tab-before.json for routes and factory-tab-measurements.json for transcribed observations. This verification used the build already checked in [the sidebar change](photo_sidebar_contrast.md). It adds no application code. It covers sequential focus on the recorded guest pages and the specified actions. Other pages of results, collapsed controls, signed-in variations and raster contrast are outside this closure.
