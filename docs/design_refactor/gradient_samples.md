# Gradient text and caption samples

2026-12-31, b54ca66. U01, U05 and U06. Browser verification only. No desktop or mobile changes.

## What was measured

- Guest featured post 221, normal and actual pointer hover. Verified the link itself used transparent text fill and text clipping with the [existing gradient stops](table_focus_return.md).
- Guest factory Default post 272 on the blog and detail page. Sampled the day 29 and month LISTOPAD, 29 and 11 px respectively, with transparent fill and a purple to gold gradient.
- Signed-in Simple Image reader, [two published boxes](published_box_formatting.md) on navy #14283b and the archive caption. On both pages the 13 px captions retained #4c5961 on a pale gradient over #fffefb. This includes the 20 user box samples excluded from the earlier CSS-only measurements.

The hidden browser used a 900 px viewport height. Widths below are requested CSS pixels. Captures are document-relative element crops, including content below the fold. A small initial capture settled scrollbar geometry before measuring. Across 54 comparisons, the displayed text, document bounds, font family, size, weight, hover flag and measured widths matched the two reference renders. No positive document or sampled local horizontal excess. Timings and line wraps can differ from earlier captures with a visible scrollbar.

## Measurements

Each cell gives the lowest individual sampled ratio and the fifth percentile. List and detail gave identical statistics for the dates and captions. A dash means outside the sampled widths.

| Width | Featured | Hover | Day | Month | Archive | Left box | Right box |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 320 | 5.011 / 6.120 | 6.387 / 8.236 | 5.245 / 5.749 | 4.955 / 5.212 | 5.187 / 5.320 | 5.231 / 5.508 | 4.606 / 5.737 |
| 390 | 4.629 / 6.053 | 5.387 / 8.178 | 5.245 / 5.749 | 4.955 / 5.212 | 4.763 / 5.448 | 4.438 / 5.676 | 4.836 / 5.524 |
| 768 | 4.876 / 6.137 | 6.526 / 8.237 | 5.245 / 5.735 | 5.212 / 5.232 | 4.833 / 5.530 | 4.475 / 5.639 | 4.833 / 5.477 |
| 992 | — | — | — | — | 5.187 / 5.425 | 4.606 / 5.507 | 4.796 / 5.566 |
| 1440 | 4.657 / 6.110 | 6.226 / 8.254 | 5.245 / 5.787 | 4.930 / 5.221 | 5.126 / 5.448 | 4.871 / 5.615 | 4.950 / 5.443 |

## Interpretation and limits

Rendered each Django response alongside two in-memory controls. One painted the same text black without the gradient, the other removed text paint while retaining the backing, including the caption gradient. Used coordinates with all black-control channels at most 12. For captions excluded a 10 px inset around the edges so dark corners outside the rounded panel could not count as letters. Decoded baseline JPEG with nearest chroma sampling and calculated sRGB luminance ratios against the blank render at each coordinate. Five 60 px solid control squares (#6d28b0, #9a4200, #755600, #14283b, #fffefb) differed by at most one level per channel at their centers. Thin strokes are more sensitive to compression.

One pixel at (44,25) in the left caption fell below 4.5 on each of the 390 and 768 list and detail pages. Shifting only the list crop origin up and left by 1, 3, 5 and 7 px gave 5.942, 7.603, 6.060 and 5.440 at the original 390 document coordinate. At 768 the corresponding readings were 6.033, 7.670, 6.132 and 5.399. The 5 px offset also moved the black reference above the selection threshold. The CSS contrast at the darkest gradient endpoint is 6.472 after composition. The isolated low readings depend on JPEG block placement. Retained the existing colors. These measurements close the named screenshot checks. They cannot establish an exact lossless minimum, a physical device result or coverage of unrelated palettes.

The isolated database copy stayed in memory. Reader logout and rollback preceded serving the snapshots. QA tabs closed, viewport reset and port 8017 verified free. Local z/work/gradient-b54ca66-controls.json contains the box fixture. gradient-b54ca66-comparison.json contains transcribed statistics and crop-offset samples. No application code changed. The [previous test run](table_focus_return.md) applies.
