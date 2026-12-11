# U07 post-list containment and filter evidence

Recorded 2026-12-04 from baseline0834ee6 in the designated phase95c checkout. This closes the reproduced regular-list long-title overflow and the recorded draft-filter combinations. U07 remains PARTIAL; full37-design/U01-U12 acceptance is not implied.

## Defect and scoped change

A169-character title containing one long unbroken segment forces the regular post-list flex content beyond its card. The text container now allows shrinking and anywhere wrapping; the action container does not shrink. An8px column gap separates content from actions. Below768px the actions occupy a separate wrapping row. The additional class applies only to the regular published/draft/scheduled row template; the trash branch is unchanged and not accepted by this pass.

## Paired browser evidence

CSS viewports320/390/768/1440, height900;30 rendered nodes per width, including actual title strong elements, date text, filter controls and action controls. Raw before/after comparison records fonts, ink, fill, background color/image and three ancestor backings. All sampled style values are identical. This establishes preservation, not numerical contrast acceptance.

| CSS viewport width | Document excess before -> after | Maximum sampled local excess before -> after |
|---|---|---|
|320|1160 ->0px|1162 ->0px|
|390|1090 ->0px|1092 ->0px|
|768|697 ->0px|698 ->0px|
|1440|160 ->0px|160 ->0px|

All12 final row-content/action pairs have zero measured intersection area. Filter-control rectangles are unchanged within0.1px at all widths. Short-row sampled rectangles remain unchanged at768/1440. Phone action stacking, title wrapping and row positions/heights intentionally change. At768 the long row grows24px. At1440 the long row's outer height is unchanged, its title spans one additional line, date position changes and actions move228.5px left into the row. Long-row action height returns from wrapped51.333px to30.333px; this is containment evidence, not acceptance of touch-target sizing. The8px separation and long-title wrapping intentionally apply on desktop too.

Four final scrolled viewport screenshots were visually inspected:320/390 show the long title contained above its actions;768/1440 retain side-by-side content/actions with separation. Screenshots use CSS viewport labels; raster dimensions can differ from viewport dimensions. The focused trash control was not activated. No overlap or clipping was observed in these recorded views; focus contrast remains open.

## Filter and navigation checks

Synthetic account2685 held exactly three draft fixtures: post286(category Alpha, tag, January2026, long title), quiz287(category Beta, February2025), poll288(category Alpha, February2026). No publication, media or external email was involved.

At each of the four widths, five filter states were recorded: all three rows; padded uppercase tag query matching only286; category Beta AND quiz AND February AND2025 matching only287; changing year to2026 showing the no-results message; Clear restoring all three rows and emptying all five filter values. All20 states have document excess0.

At390, native Tab advances search -> category -> type -> month -> year -> Clear; Enter on Clear resets all fields. With an Alpha search, Tab from Clear reaches the long title and Enter opens edit286 with the expected body. A pointer click on short title Gamma opens edit288 with the expected body. No edits or saves were made. A prior semantic click on the long wrapped title did not navigate whereas Enter did; pointer hit-testing for long title fragments remains unaccepted. Do not treat that ambiguous tool interaction as a repaired application defect.

## Validation and durable artifacts

Django check clean; makemigrations --check --dry-run reports no changes. Full suite276 tests in99.269s, OK. Existing missing-staticfiles warning remains. Final source formatting only restores an unrelated closing-style indentation and indents the new CSS; tested CSS declarations/selectors and rendered markup are unchanged by this whitespace cleanup.

Raw files in `C:/Users/mario/Documents/Codex/2026-10-10/z/work/`:
- `u07-list-before.json`, `u07-list-after.json`, `u07-list-comparison.json`, `u07-list-geometry.json`.
- `u07-list-fixture.json`, `u07-list-filters.json`, `u07-list-navigation.json`.
- `u07-list-check.txt`, `u07-list-migrations.txt`, `u07-list-suite.txt`, `u07-list-cleanup.json`.

Screenshots in `C:/Users/mario/Documents/Codex/2026-10-10/z/outputs/`: `u07-list-after-320.png`, `u07-list-after-390.png`, `u07-list-after-768.png`, `u07-list-after-1440.png`. Earlier temporary final artifacts expired; the retained before evidence was paired with regenerated final measurements, filter/navigation checks and inspected captures, copied durably before cleanup.

## Cleanup and next scope

Synthetic user2685, draft posts286-288, categories1/2 and tag2 were removed under isolated-database, identity, exact-content/status/no-image, exclusive-use and cascade guards. Original owner2673 posts remained identical across cleanup. Guest Prijava/Registracija verified logout; viewport reset; tab4 closed; browser2 tabs empty. Identified own8017 server stopped; no listener remains.

Continue grouped U07 list/editor controls, target sizes, text/focus contrast and remaining editor features/persistence. Published/scheduled/trash-specific interactions, long-title pointer hit-testing and other autosave/recovery cases remain open. No timer/cross-tab/network-failure browser acceptance. U06/U11 core remain accepted for recorded fixtures; the other ten journeys and photographic-calendar/custom-content matrix remain partial. Do not repeat this bounded containment or the five recorded draft-filter states.


## Normal-control audit from retained evidence (2026-12-04)

Reanalysis of the retained four-width final samples, not a new browser run: actual field text has contrast15.426285 on white; Uredi4.500783 and Premjesti u otpad4.527517 on their recorded white backing. These normal text colors meet4.5 in the recorded state. Clear is4.448582 against the filter strip #f8f9fa, below4.5; its #6c757d foreground needs a scoped repair. All six filter controls are26px high; regular row actions are30.333px high. This identifies the next mobile/tablet target-size work without claiming it is fixed.

Raw calculation: `z/work/u07-list-control-audit.json`, using sRGB relative luminance and recorded transparent ancestor composition up to the first opaque layer. The navigation evidence contains partially progressed CSS focus transitions on select/Clear controls; near-zero alpha/radius values are not settled focus evidence. Capture settled focus and inspect its whole indicator before making a numerical focus claim. No new application change, browser pass, test run or cleanup is claimed by this calculation.

## List-control repair accepted for the recorded fixture (2026-12-11)

Six filter controls and regular-row actions now have 48px minimum height below 992px. The recorded filter height was 26px and row actions 30.333px. Clear foreground/border changes from #6c757d to #495057; its normal text contrast on #f8f9fa rises from 4.448582 to 7.756631. Scoped keyboard focus uses an opaque 2px #084298 outline: 8.881809 against the filter strip and 9.362418 against white. Wrapped title links use inset alignment (outline-offset:0) to retain their indicator within the row. These color/focus changes intentionally apply to desktop too; desktop control dimensions are preserved.

Four paired browser samples at 320/390/768/1440 compare 24 nodes each. Sampled fonts, foregrounds, fills, images and ancestor backings remain identical except the intended Clear color; 1440 rectangles have no differences above 0.1px. Document and sampled local overflow remain 0. Control geometry samples record no intersections. Thirty-six native Tab states retain the settled 2px outline. Mobile/tablet control heights and resulting vertical row movement are intentional. This closes these controls, not every possible filter option or all U07 states.

Final native Chrome captures were inspected at CSS viewports 320x900, 390x900, 768x900 and 1440x900: `z/outputs/u07-controls-native-{width}.png`, raster dimensions exactly twice the CSS dimensions. Phone captures are scrolled viewport views; they are not full-page screenshots. All six filters, both synthetic rows and actions are visible without observed control intersection. Normal-state captures lose keyboard focus when opening the DevTools capture menu; focus claims instead use retained measurements plus live native screenshot inspection. At 390, search `Short` leaves one row; five Tab presses reach Clear with its indicator visible, and Enter clears search and restores both rows. Subsequent Tab reaches title, Uredi and trash; Uredi/trash indicators were visually inspected without activating trash. A coordinate click within a wrapped line of the long title opens edit post290 (HTTP200); Back returns to the draft list. This resolves the earlier unaccepted long-title pointer case for this fixture. The narrow tablet year selector remains unchanged; exhaustive option-text/arrow clearance is outside this bounded result.

Validation for the unchanged template SHA256 `5fac02ac238ef32916711c8aecbc6e25f4f5df42b6fd348e3df9d10e52d85a48`: 276 tests passed in85.979s, system check clean, no migration changes. These existing results were inspected and reused; no redundant rerun is claimed. Raw: `z/work/u07-controls-{before,after,focus,geometry,comparison,contrast,fixture,cleanup}.json`, `u07-controls-{check,migrations,suite}.txt`, and `u07-controls-native-resume.json`. Earlier unavailable-browser/locked-screen notes in raw artifacts describe interruptions superseded by this completion.

Cleanup: logout POST302 and guest Prijava/Registracija inspected; device emulation disabled, DevTools and own Chrome window90771530 closed. Own QA server stopped and port8017 listener absent. Guarded cleanup removed user2686, posts289/290 and their sole Profile/AccountStatus rows; original owner2673 user/profile/posts stayed identical. No media or external video was touched. An inaccurate native accessibility click briefly opened an unrelated bookmark during cleanup; immediately returned without submitting anything. Use screenshot coordinates when native Chrome accessibility geometry is stale.

NEXT grouped video authoring label/error association and video-only draft recovery candidates, native video/status persistence, then remaining editor/list states. Full37/U01-U12 remains incomplete; U06/U11 core remain accepted in their documented scope.
