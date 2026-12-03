# U07 local draft account isolation

Recorded 2026-12-02 and completed 2026-12-03, based on a72fb5a. This closes the recorded account-switch/local-reload defect, not all U07 or all 37 designs.

## Problem and change

The new-post script used one shared localStorage key and one shared sessionStorage clear flag for every author. The browser reproduced author A's title and formatted content appearing after signing in as author B. The script now uses the existing server-rendered per-user data-local-draft-key for both draft storage and its clear flag. Saving B's draft therefore cannot clear A's unsaved draft.

Legacy shared data has no reliable owner. It remains stored but is never automatically assigned to the next signed-in user. No automatic migration or deletion of that data is performed. This intentional recovery behavior applies at every viewport. There is no intentional desktop styling change.

The template's ckeditor5CompatibilityShim adapts the rendered CKEditor5 instance to the legacy CKEDITOR interface; the legacy name alone is not evidence that content recovery is broken.

## Browser and layout evidence

Paired CSS viewports 320/390/768/1440, height900: 105 visible form, control, label and actual SVG/path nodes per width. The final comparison has no sampled font, ink, fill, background/image, three-ancestor backing or rectangle differences (0.1px rectangle tolerance). Document and sampled local excess are0 throughout. The retained geometry and inspected screenshots show no new overlap from this storage-only change; this is not blanket acceptance of existing toolbar target sizes or focus contrast. Scrolled viewport screenshots at all four widths were inspected and saved; their filenames identify CSS width, not raster width.

At390, refreshed durable evidence records B's local title/body surviving reload; A opening an empty form while B has an unsaved draft; A's own reload; B returning to its own draft after A edits; and A's unsaved draft surviving B's automatic navigation-save and subsequent empty new form. Finally A's navigation-save also returns to an empty new form. Both navigation saves created only synthetic draft posts, never published posts.

Prior editor interaction at1440 saved heading3, bold, centered text and line-height2. The resumed390 Uredi readback again rendered `<h3 style="line-height:2;text-align:center;"><strong>A draft must remain separate</strong></h3>`; isolated database readback matched. The initial local reload also retained bold text. These are bounded feature proofs, not all toolbar features.

Artifact recovery note: temporary after/flow files from the earlier session disappeared. Four-width measurements/screenshots and the account-switch sequence were regenerated and copied to durable work storage. The raw flow entry named 'B automatic save server readback' contains no values: clicking the title did not open the editor, so that entry is inconclusive, not acceptance. Draft list destination and guarded database readback establish B's saved values; the explicit Uredi control establishes A's formatted browser readback. Title-link navigation remains an observed U07 list-control follow-up.

## Tests and artifacts

Five Node built-in tests execute the actual template script with lightweight storage/form/editor adapters: account isolation, ignored unowned legacy data, scoped automatic-save clearing, bound server retry precedence, and correction after browser-invalid navigation. Before repair3 failed and2 passed; after repair all5 passed. Full Django suite:276 tests in72.086s, OK. Django check clean; makemigrations --check --dry-run: no changes. Existing missing-staticfiles warning remains.

Durable artifacts under `C:/Users/mario/Documents/Codex/2026-10-10/z/work/`:
- `u07-local-before.json`, `u07-local-after.json`, `u07-local-comparison.json`.
- `u07-local-account-before.json`, `u07-local-reload-before.json`, `u07-local-account-flow.json`.
- `u07-local-tests-before.txt`, `u07-local-tests-after.txt`, `u07-local-suite.txt`, `u07-local-cleanup.json`.
- `u07-local-final-320.png`, `u07-local-final-390.png`, `u07-local-final-768.png`, `u07-local-final-1440.png`: scrolled viewport captures.

## Cleanup and remaining scope

Synthetic accounts2683/2684 and their draft posts282-285 were removed after database, username, empty-email, title/content/status/no-image and cascade guards. Original owner2673 posts remained identical. No media or external email was used. Guest Prijava/Registracija verified logout; viewport reset; tab3 closed; browser2 tabs empty. Identified own QA server stopped and8017 listener absent.

U07 remains PARTIAL: finish remaining editor controls/targets/contrast/focus and feature coverage, list-filter and title-link behavior, and remaining autosave/recovery cases. No timer, cross-tab or network-failure browser acceptance is claimed here. U06/U11 core remain accepted for recorded fixtures; the other ten journeys and photographic-calendar/custom-content scope remain open. No new37-design tour.
