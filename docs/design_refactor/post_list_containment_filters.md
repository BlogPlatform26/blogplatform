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
