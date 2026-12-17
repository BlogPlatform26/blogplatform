# U05 comments and likes in eleven core designs

On 2026-12-17 the browser compared the changes with a7e84fd at 320, 390, 768 and 1440 CSS pixels wide, each 900 high. The sample covered Default, Dark and Classic with both sidebar positions, Simple Pattern, Simple Image, Simple Retro, Studio (soho) and Magazin.

The local server rendered a synthetic post and a reader's own comment through Django in a memory copy of the QA data. It captured a liked detail page and list, an unliked detail page and a restricted detail page. Each client logged out and its transaction rolled back. The browser received GET-only snapshots with application styles and scripts. The server restarted after template edits.

## What changed

| Surface | Before | After |
| --- | --- | --- |
| Dark and Dark Right comment text at rest and during input | 3.779 and 2.476 | 17.404 in both states |
| Dark hint | 1.066 | 10.838 |
| Dark static like count and thumb | 1.154 | 11.758 |
| Classic and Classic Right hint | 4.299 | 6.725 |
| Studio field width at 320 and 390 | 50.43 and 120.43 px | 183.33 and 253.33 px |
| Magazin field width at 320 and 390 | 102.43 and 172.43 px | 235.33 and 305.33 px |
| Simple Pattern and Simple Image field width at 768 | 140.14 px | 273.04 px |

The Dark composer uses the theme's opaque #1a1a1a under white text and a #ccc hint. Its static count uses #ccc over #111. The Classic hint uses #595959 over the existing translucent field. These changes apply on desktop too. Submit moves under the field below 480 px on Studio and Magazin and from 768 through 991.98 px on the two Simple layouts. Field height stayed 86 px.

Studio's long profile name pushed the menu outside its row by 36 px on the smallest phone and 39 px in the desktop sidebar. It now wraps where necessary. The desktop sample row intentionally grew from 34 to 38.40 px while preserving the original control sizes. Follow and menu measured 48 by 48 px at all three smaller widths. At 320 the document excess fell from 6 px to zero. Tab from Follow, Enter on the menu and Escape returned focus to the trigger. No account actions were submitted.

## Evidence and limits

- 176 paired page states and 1,760 paired element or pseudo-element measurements. Compared computed text fill, backing layers with alpha, element opacity, size, position, font size, local horizontal excess and control intersections. Checked both icon pseudo-elements and their parent action labels. No final document excess, sampled local excess, control collisions or font size differences. At 1440 action and comment sizes stayed fixed. Edit and delete icons had vertical variation up to 0.88 px.
- 44 additional paired focused fields used a synthetic value and autofocus. All had visible focus. At 390 on Dark, Enter opened the reader's editor, Tab reached Save then Cancel and Enter on Cancel returned visible focus to Edit. Restricted pages kept the count static and omitted the composer.
- Inspected scrolled viewports including Dark Right at 390 and Simple Pattern at 768, plus the open Studio menu at 320. Local evidence in z/work/u05-core-render.json and z/work/u05-core-reader-comparison.json contains server results, selected browser measurements and aggregates. The latter contains a transcribed subset of DOM results.
- Django check and migration dry run passed. All 316 Django tests passed in 110.911 seconds and all 12 Node tests passed. The test runner warned about the absent collected staticfiles directory. Local logs use the u05-core-reader- prefix.
- Pointer states, ancestor transitions, custom palettes, desktop target sizes, additional role and navigation paths and the wider U01–U12 and design matrix remain open. No live mutations or end-to-end submissions were attempted in this pass.
