# U07 draft validation recovery and mobile edit containment

Verified 2026-12-02 against the 9f8ccc6 baseline in the sole phase95c worktree. This closes the recorded recovery/containment defects, not the whole U07 journey or all37-design acceptance.

## Problems and changes

An invalid dashboard edit redirected to an unbound form, losing the submitted revision. The view now renders the bound form, including its title and category selection, while leaving the saved post untouched until correction. A new-post validation error also discarded the identity of an existing autosaved draft; the hidden field now uses the validated form instance so correction updates that draft instead of creating a duplicate. Bound server responses take precedence over local restoration/clear-on-return logic. Invalid browser-required fields are checked before marking an automatic navigation save as submitting.

The edit options grid overflowed by147px at320 and77px at390. Its single-column track and nested grid items can now shrink to available width below992px. No intentional desktop styling change. Validation recovery intentionally changes behavior at every viewport.

## Browser evidence

Paired CSS viewports320/390/768/1440, height900, authenticated synthetic owner2673; new form105 sampled visible nodes, edit form106 per width. All sampled actual fonts, child ink/fill, backgrounds/images and three ancestor backings are unchanged. New-form rectangles are unchanged at every width; edit768/1440 rectangles are unchanged within0.1px comparison tolerance. Only phone options widths/wrapping and dependent vertical positions change intentionally. Document and sampled local excess are0 in all eight final states. Separate edit-control geometry:32 visible controls per width, no measured overlaps or clipping outside the form.

Native390 invalid edit retained the whitespace title and `Unsaved QA U07 revision must survive`; correction/save/reopening showed the same revision. Invalid new-form navigation to Skice retained whitespace title and `New QA U07 retry content`, despite the automatic-save clear flag; correction/save/readback succeeded. Existing-autosave identity retry is proven by server regression tests, not by a fabricated browser autosave-ID injection. At768, Tab from Objavi then native Enter on Spremi kao draft reached the draft list. Published/draft/scheduled/trash links reached the corresponding populated/empty lists with document excess0. This does not accept every client-side list-filter combination.

File-control focus was inspected in scrolled screenshots at all four widths;320 was recaptured after native Tab/Shift+Tab because the earlier locator-focused measurement was below the viewport. Existing translucent focus and30px file control remain unchanged and are not numerical focus/target acceptance.

## Validation and durable artifacts

Nine meaningful authoring tests cover empty autosave, same-ID update/save/publish, bound new validation, direct create/edit/correction, owner/status filtering, ownership denial, dashboard edit recovery and autosave retry identity. The two recovery probes failed before repair (`u07-recovery-before.txt`). Final full suite:276 tests in64.763s, all pass; Django check clean; makemigrations --check --dry-run reports no changes. The existing missing-staticfiles warning remains.

Raw files in `C:/Users/mario/Documents/Codex/2026-10-10/z/work/`:
- `u07-new-before.json`, `u07-new-after.json`, `u07-edit-before.json`, `u07-edit-after.json`, `u07-comparison.json`.
- `u07-edit-error-after.json`, `u07-edit-readback.json`, `u07-new-error-after.json`, `u07-new-readback.json`, `u07-navigation.json`.
- `u07-edit-geometry.json`, `u07-focus.json`, `u07-suite.txt`, `u07-check.txt`, `u07-migrations.txt`, `u07-cleanup.json`.
- `u07-edit-before-390.png`, `u07-edit-after-390.png`, and `u07-options-after-320.png`, `u07-options-after-390.png`, `u07-options-after-768.png`, `u07-options-after-1440.png`: scrolled viewport captures, CSS widths in names, not full-page images.

## Cleanup and next scope

Synthetic posts280/281 were removed only after database/owner/title/content/status/no-image guards; owner2673 retains original published post229. No media or external email was used. Browser logout showed Prijava/Registracija; viewport reset, QA tab closed, browser2 tab inventory empty. The own server stopped and8017 listener was confirmed absent. This also resolves the earlier unavailable-session cleanup limitation.

U07 remains PARTIAL. Next group: actual editor feature/save/readback, remaining control associations/targets and numerical contrast/focus, local autosave/recovery behavior, and untested list-filter combinations. The legacy script uses CKEDITOR through the template's ckeditor5CompatibilityShim; this name alone does not establish a compatibility failure. Timer autosave and cross-tab recovery are not accepted by endpoint tests. Local account-switch/reload and basic formatted readback were subsequently recorded in post_local_draft_isolation.md. U06/U11 core remain accepted only for documented fixtures; the other ten journeys and photographic-calendar/custom-content matrix remain open. No new37-design tour.
