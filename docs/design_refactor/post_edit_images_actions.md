# U07 direct authoring and image removal

2026-12-20, baseline `96da16f`. The direct editor removed existing images before checking the post. A bad video link or missing category could lose the main image and gallery entries even when the edit failed. Both editors could leave a partial edit if tag persistence failed. Direct creation returned a draft to the home feed where the author could not see it.

## Behavior

- Direct creation now takes drafts and scheduled posts to their matching lists. Immediate publication still returns home. The direct edit return link follows the saved status, including after a rejected publication. These navigation changes apply on desktop too.
- Both edit paths validate before saving the post, gallery records and tags together. Storage cleanup runs after commit and checks references from posts and gallery images. A failed cleanup may leave an unused file. Newly uploaded file cleanup after rollback and concurrent changes remain separate concerns.
- A missing stored file reproduced an additional server error during size validation. Existing image previews are rendered separately. A bound edit without a new main upload now leaves that field out of validation. Replacement files still undergo validation. This allows editing and explicit removal of a broken reference. It cannot recover lost bytes.
- Both edit forms associate labels with the title, content textarea, upload, date and tags. Added files have numbered input names for assistive technology. Main and gallery deletion controls have distinct accessible names. The return link has a visible keyboard outline at all widths.

## Paired browser results

Hidden browser with 900 px viewport height. Measurements below are rounded CSS pixels. Each edit contains three synthetic previews. Each row has zero document and sampled local horizontal excess, with no measured control intersections. The enlarged labels also clear adjacent controls. At 1440 all sampled rectangles, fonts, text fills and backgrounds match the baseline. Mobile and tablet edit forms grew by 38–39 px to accommodate the labels.

| Width | New return height | Edit return height | Direct delete label | Dashboard delete label |
|---|---|---|---|---|
| 320 | 37 → 48 | 30 → 48 | 30×17 → 58×48 | 30×17 → 70×48 |
| 390 | 37 → 48 | 30 → 48 | 30×17 → 93×48 | 30×17 → 55×48 |
| 768 | 37 → 48 | 30 → 48 | 30×17 → 69×48 | 30×17 → 64×48 |
| 1440 | 37 | 30 | 30×17 | 30×17 |

The checkbox itself stays 16×16. The inspected 320 px viewport crop shows the main image and two gallery items. System font and actual child fills and backing chains matched across all 12 pairs. At 320 the edit fields use 12.8 px and delete labels 11.2 px with #212529 on white. Publish and draft buttons use white on #0d6efd and #6c757d. Small edit text and desktop touch sizes remain open.

## Interaction evidence

- At 320, Space checked and unchecked the main image. Tab reached the first gallery checkbox with a 2 px #084298 outline. Enter on the return link opened the draft list. Both editors exposed three distinct image choices and a named second file input after adding a field.
- At 390, direct creation showed the new draft and scheduled post in the appropriate lists. Direct editing switched a draft to scheduled and back to draft, clearing the time. The scheduled input read back 26 December 2027 at 14:35 local, stored as 13:35 UTC. Immediate publication opened the canonical post with its heading and body. Reopening each status showed the matching return link and all three previews with natural width 300. Clicking the main label twice selected then cleared it.
- The initial synthetic image route served previews without stored bytes. The resulting edit error is recorded in the first run. A separate run used stored in-memory files. The final regression run deliberately omitted the main file from storage and confirmed successful scheduling and time readback. The 12 layout samples were identical to the first repaired run.
- Browser deletion submissions were disabled. Removal, invalid input, shared references, ownership boundaries, rollback and commit timing were tested in Django with in-memory storage. No real media, external email or persistent post writes. The local servers used in-memory copies of the synthetic database on port 8017. Signed sessions were logged out, temporary tabs closed, viewport reset and servers stopped.

## Verification and limits

Django system check and migration dry run were clean. All 8 targeted tests, 16 Node tests and 332 Django tests passed. The full Django run took 142.317 seconds. The test runner warned that the collected staticfiles directory was absent. Browser checks served the local static sources.

Local evidence under `z/work/` uses the prefix `u07-actions-`. The files `before.jsonl`, `after.jsonl`, `stored.jsonl` and `missing.jsonl` record server transitions. `comparison.json` records transcribed browser measurements. `red.txt` contains the first failing tests. The final checks are in `final-{targeted,check,migrations,node,suite}.txt`.

Still open for U07 are actual upload and replacement journeys, gallery validation, session loss, simultaneous writes and remaining direct recovery cases. This pass covers only the named fixtures.
