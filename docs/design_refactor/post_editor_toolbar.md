# U07 post editor toolbar and saved line spacing | 2026-12-12

## Paired browser measurements

Compare d3b5168 and the final templates on a local synthetic account with one draft containing a plain paragraph. Each of four routes at each width had 21 main CKEditor buttons plus one line-spacing select. This extends [the earlier dashboard phone sample](phase78d_new_post_mobile_toolbar.md) to tablet, edit and standalone forms.

Toolbar heights in CSS px, before / after at a 900 CSS px viewport height.

| Form | 320 | 390 | 768 | 1440 |
| --- | --- | --- | --- | --- |
| Dashboard new | 362.542 / 364 | 258.958 / 260 | 84.083 / 104 | 46.396 / 46.396 |
| Dashboard edit | 234.927 / 364 | 159.458 / 260 | 84.083 / 104 | 46.396 / 46.396 |
| Standalone new | 311.354 / 364 | 259.563 / 260 | 197.240 / 312 | 84.083 / 84.083 |
| Standalone edit | 363.146 / 364 | 311.354 / 312 | 234.927 / 364 | 84.083 / 84.083 |

- Phone dashboard edit and all tablet forms previously had 16 px wide split arrows and approximately 30 px button heights. Other sampled phone routes used 44 px. All 264 main controls at 320/390/768 now measure at least 48 by 48. The select keeps its 72 px width. Closer margins avoid a third dashboard row at 768. Tall stacks in narrow columns remain a tradeoff.
- No document excess, local horizontal excess over 1 px on the measured controls, wrappers, toolbar, editor and form, or pairwise main-control intersections over 0.1 px along both axes. Across 352 pairs the control names and sampled normal styles matched. All 88 desktop control rectangles matched to 0.001 px, including the compact split arrows. The 48 px rule stops at 991.98 px.
- Per view, 76 computed style samples included controls, visible labels, SVGs and paths. Sampled fonts, text color, WebKit fill, SVG fill, opacity and first painted backing matched. Normal icon path #333 on white measures 12.635 to 1. Spacing #111827 on white measures 17.740 to 1. Active Bold path #2977ff on #dbecff measures 3.371 to 1. Disabled icons have reduced opacity and are excluded from enabled contrast claims.

## Keyboard and overlap

Alt+F10 followed by Right moved through 21 buttons including split arrows and disabled tools in each representative view. Shift+Tab from the editor reached the native spacing select separately. A three CSS px inset outline (#084298, computed 2.667 px in this browser) measures 9.362 to 1 against white and 7.782 against active Bold. The main control outline intentionally applies on desktop and on focus after pointer input because Alt+F10 following a click did not consistently match focus-visible.

At 320, a pinned multi-row toolbar in the intermediate build covered the first paragraph after keyboard return. The toolbar ended at 364.667 px while the line occupied 314.083 to 337.333 px. On phones and tablets the toolbar now moves with the document. In a settled 320 standalone edit run the toolbar ended at 651.250 px and text began at 665.417 px. Escape on Heading kept focus there in IAB. Two Tabs reached spacing then the visible editable text. Measurements during smooth scrolling can be outside the viewport. The settled button ranges were 289-649, 42-298, 198-298 and 224-296 px respectively.

Reviewed scrolled IAB viewport screenshots in CUA output at 320 (standalone edit), 390 (dashboard edit), 768 (dashboard new) and 1440 (standalone new). No standalone PNGs. Long-document cursor tracking, small landscape heights and alternate browsers remain outside this sample.

## Editing and persistence at 390

A selection of the test paragraph accepted Bold, Italic, Underline and Strikethrough. Undo removed strike, Redo restored it, Remove Format cleared the inline marks and Undo restored them. A standalone draft save retained the four marks and line height 2 in dashboard edit. Changing the block to a heading, centering it, setting spacing 2 and saving through the dashboard retained the HTML, but both editors initially displayed 1.5 after reload. Editing the imported heading to 2.5 and undoing lost its initial line height and left the dropdown at 2.5.

The four forms now share one spacing script. Imported block styles can arrive before the custom converter. Updating the original attribute immutably preserves the previous style for Undo. The select follows selection and data changes. Standalone forms can show a saved tight dashboard choice without adding those choices to every new post.

- After repair the centered heading read 2 on load, 2.5 after editing, 2 after Undo and 2.5 after Redo and dashboard readback. The rendered line heights were 49.42 and 61.775 px. Dashboard spacing 0.8 also survived standalone readback.
- For a plain paragraph, Undo returned to the unstyled default, Redo restored 2, and the dashboard read 2 after a standalone save. Changing to 1.15 then undoing restored 2 and 30 px rendered line height. The unstyled select default is 1.5 while the inherited paragraph CSS computes to 23.25 px at 15 px font size. The repair concerns explicitly saved styles.
- Restored the plain fixture before final paired measurements. Validation covered a single selected block. Mixed selections, unsupported imported CSS values and exhaustive menu option handling remain open.

## Gates and next work

All 280 Django tests passed in 58.012 s. System check passed and no migrations were detected. Ten Node tests passed, including three new spacing cases and seven local draft cases. Logout, viewport reset, tab closure and own server shutdown verified. Checked the original draft text and all deletion relationships before removing temporary user 2691 with its profile and status and draft 296. Owner 2673 was unchanged.

Local evidence under `z/work/u07-tools-` includes `fixture.json`, `before.json`, `after.json`, `comparison.json`, `interaction.json`, `cleanup.json`, `node.txt` and `final-{check,migrations,suite}.txt`. The browser files contain compact transcriptions of emitted CUA measurements and calculated comparisons, not complete DOM exports.

Continue with post editor menus, color pickers, link and list tools, then native publication, scheduling, trash, cancel and remaining autosave cases. U07 and full design acceptance remain partial.
