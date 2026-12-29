# U09 live editor reset and validation

2026-12-29 against cf89ec4. On Magazin, entering 97 for a blog title with maximum 96 prevented the browser from submitting “Vrati sve naslove”. The server already ignores discarded sizes on reset. Only that submit button now bypasses form validation. Saving retains native and server validation.

## Browser results

Compared Simple Pattern titles and backgrounds and Magazin titles at 320, 390, 768 and 1440 by 900 CSS px. All 56 measured buttons kept their rectangles and font sizes. Visible field values matched across the 12 pairs. No horizontal document excess, local form or card excess above 1 px, or control intersections above 0.5 px. Buttons stayed 48 px high through tablet. Desktop card buttons stayed 26.53 px and bottom actions 29.63 px.

The two bottom reset actions had #6c757d on #f8fafc (4.482). Their new text fill is #495563 on the same backing (7.265). The editor form buttons have a solid #084298 keyboard outline. These changes include desktop. All 24 rendered field labels on Simple Pattern have targets. Four sliders share the visible size labels with their numeric fields. The four “Vrati” actions now have distinct accessible names.

- On all four widths the invalid title blocked reset before the fix. Afterward Save still returned focus to the invalid field. Tab from Save and Enter on Reset reached the reset result with size 32 each time. Inspected 320 px scrolled viewports for validation and keyboard focus.
- On Simple Pattern, Shift+Tab from each card's first select and Enter restored only that group in sequence. All 16 results matched across widths including number and range values. Reload discarded the unsaved card changes. The 16 card buttons and eight bottom reset stops had visible focus and hit-testable centers.
- The background reset result was opened directly after a Django client submission. Simple Pattern returned from custom color to paper pattern. Browser multipart submission, upload deletion, iframe rendering and physical touch were outside this check.

## Server and test scope

Django ran on an in-memory backup of the synthetic database with in-memory storage and locmem email. The browser used rendered snapshots with a local form dispatcher for title reset. The dispatcher selected the pre-rendered result by submit action. Django persistence was exercised separately. All 14 title and date fields matched defaults after reset on Simple Pattern, Magazin, Simple Retro, Simple Image, Default and Ponoćna elegancija. The sampled content background remained unchanged. Resetting backgrounds on the three Simple variants restored the content color and preserved all 14 title and date fields.

Passed 21 targeted and 407 full Django tests (123.350 s full), 31 Node tests, system and migration checks. Local z/work evidence includes design-reset-before.json, design-reset-after.json, design-reset-comparison.json (transcribed browser samples) and design-reset-final-{targeted,check,migrations,node,suite}.txt. Signed out and rolled back the synthetic account. Restarted the QA server after template edits, reset viewport, closed hidden tabs and verified port 8017 free.
