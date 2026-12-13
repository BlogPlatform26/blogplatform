# U07 list formatting after saving a draft | 2026-12-13

Reproduced [the mixed draft finding](post_mixed_spacing.md) on c383e9a. The two list containers rendered as iv., iii. and square bullets before saving. Saving at 390 through standalone edit removed the style, start and reversed attributes. Standalone readback at four widths and dashboard edit at 390 showed 1., 2. and round bullets.

The shared HTML cleaner retains one CKEditor list-style-type declaration for recognized numeric, letter, Roman or bullet markers on the corresponding list. Other CSS continues through the existing property set. Only ordered lists retain numeric start and boolean reversed. An exception while cleaning an autosave now returns an unsuccessful response before any database save. The previous draft stays intact.

## Paired standalone readback

Restored the original synthetic HTML before saving through the same form at 390 on the restarted QA server. All four fresh page loads showed lower Roman numbering from 4 in reverse and square bullets. The author-chosen markers intentionally change on desktop too. Existing posts whose formatting was already stripped cannot recover it from the stored HTML.

| Width | Ordered list x / y | Bullet list y | Both widths | Both heights |
| --- | --- | --- | --- | --- |
| 320 | 52.33 / 711.27 | 779.36 | 200 | 52.09 |
| 390 | 52.33 / 660.58 | 728.68 | 270 | 52.09 |
| 768 | 212.31 / 674.73 | 742.82 | 223.38 | 52.09 |
| 1440 | 388.33 / 384.98 | 453.07 | 543.33 | 52.09 |

All 52 sampled rectangles rounded to 0.01 CSS px and computed styles matched. Samples include the editable area, heading, both lists, four items and their text spans and trailing paragraph. First spans use Arial 15 px, weight 400, line height 23.25 px with black color, text fill and fill, opacity 1 and a white backing. No document or sampled local horizontal excess, or vertical intersections between adjacent heading, items and trailing paragraph.

At 390 the dashboard showed the same markers, accepted text appended to the first item, and saved the draft again. Standalone readback retained the edited text and markers. Inspected four IAB viewport screenshots at 900 CSS px height after that second save. Images were reviewed in CUA output only. No desktop layout rules changed.

## Verification

Five new tests cover nine marker styles, invalid properties, the fallback without CSS support, autosave to explicit save and failed processing. Auto-save here refers to Django requests. The browser checks used explicit draft buttons. No claim about timer-driven network saving or all box workflows. The shared sanitizer also serves boxes. No attempt to reconstruct lost styles in old posts.

287 Django tests passed in 68.814 s. Twelve Node tests passed. Django check clean, no migration changes. Local z/work/u07-markers-{fixture,old-save,before,after,comparison,cleanup}.json includes original and saved HTML and transcribed CUA comparisons. Full browser arrays were session-local. Logs under u07-markers-targeted.txt, u07-markers-node.txt and u07-markers-final-{check,migrations,suite}.txt. Guest confirmed, viewport reset, QA tab closed, listener stopped. Guarded cleanup removed temporary author 2695, profile, account status and draft 303. Owner 2673 retained.
