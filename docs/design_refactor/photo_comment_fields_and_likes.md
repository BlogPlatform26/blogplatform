# U05 comment entry and restricted likes

2026-12-16. Baseline 415cc98. Dimni akordi and Kraljevska pozornica use the shared comment form. Its translucent white field was overriding each theme's backing. On Kraljevska the restricted like label and thumb also inherited dark muted text on burgundy. The two designs now use opaque field backgrounds. The restricted label on Kraljevska uses the light color of its regular like button. The restriction still prevents submission.

## Contrast from computed fills and backgrounds

| Element | Before | After |
| --- | ---: | ---: |
| Dimni typed text | 2.986 | 13.884 |
| Dimni placeholder | 1.941 | 10.464 |
| Kraljevska typed text | 4.177 | 13.821 |
| Kraljevska placeholder | 2.963 | 7.867 |
| Kraljevska restricted like and thumb | 1.106 | 16.075 |

Ratios use browser text fill including placeholder alpha. The old 48% white field was composited over each post. Dimni uses the 84% brown layer over the theme base for the table. White behind that layer would give only 2.322 for the old input. The new #281711 and #fff0e2 field backgrounds are opaque. The regular like and thumb retain 14.315 and 16.075 respectively. The comments link and icon give 6.877 on Dimni with white behind the post layer, and 12.541 on the solid Kraljevska post.

## Browser evidence and limits

Django rendered posts 126 and 125 from a read-only QA database snapshot copied to memory. Each server used fresh synthetic sessions in memory and logged them out after rendering. The loopback server exposed GET previews of those results. It did not expose a login or write action. Cases include a reader with an active like on the blog and detail, restricted reader detail and owner detail. In the restricted state the count remained static and the new comment field was absent. The reader retained the unlike wording on both routes.

Hidden browser at 320, 390, 768 and 1440 by 900 CSS px. In 32 pairs, 480 sampled rectangles and font sizes were unchanged. Document and sampled local horizontal excess, action intersections and changed comment destinations were zero. Fields were 86 px high. Dimni widths were 227.33, 297.33, 458.51 and 426.76. Kraljevska widths were 196.67, 266.67, 479.84 and 435.76. Desktop color and focus changes are intentional. Existing 1440 like and comments heights of 25.33 and 21 px remain a separate target issue.

The shared form's focus rule suppressed the intended keyboard outline. The shared focus-visible selector now overrides that rule. A separate QA-only variant prefilled the field and supplied autofocus. All 12 focus samples across these designs and Default changed from no outline to solid #163b76, measured 2.667 px. On both dark themes the settled 390 px white halo measured 5 px and the outline contrast against white was 10.93. Inspected 390 px focused field crops and 1440 px status and empty field crops. Default used a different synthetic reader after the change. These checks cover rendering and focus styles. They do not establish native Tab order, new submission behavior, custom palettes or other themes.

Django check and migration dry run passed. All 315 Django tests passed in 69.816 seconds and 12 Node tests passed. Django warned about the absent staticfiles collection directory. Local evidence includes z/work/u05-photo-actions-comparison.json and the node, final-check, final-migrations and final-suite logs under the same prefix. All QA servers stopped, hidden tabs closed and viewport reset.
