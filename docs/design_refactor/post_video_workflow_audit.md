# U07 video workflow audit, 2026-12-05

Source inspected: design-refactor HEAD1027791, with the existing uncommitted list-control CSS draft retained. No application changes in this audit. User reported adding video support; this checkout already contains video_url, migration0041, the YouTube extractor, four authoring forms and two iframe render locations. Migration0041 is present in this checkout's initial commit13808f7. This does not establish that any newer implementation in another checkout has been incorporated; no original repository was accessed and no merge was performed.

## Server evidence

Two bounded tests exercised four route families using Django's test client and a disposable in-memory test database. They passed in1.096s; system check clean. Existing missing-staticfiles warning remains. No real mail, upload, external video request, existing QA fixture write or browser action occurred. These are exploratory checks, not additions to the276-test application suite and not browser acceptance.

| Route | Combined invalid title/video preserves input and avoids DB write | Corrected video save/readback, then removal | Video error text in combined-error HTML | Label associated with field | Missing aria-describedby target |
|---|---|---|---|---|---|
| Dashboard new | Yes | Yes | No | No | id_video_url_error |
| Dashboard edit | Yes | Yes | No | No | id_video_url_error |
| Direct new | Yes | Yes | Yes | Yes | id_video_url_error |
| Direct edit | Yes | Yes | Yes | No | id_video_url_error |

When video is the only invalid field, its error text occurs in all four responses. Dashboard displays the first form error as a global message; when title is also invalid, it omits the video error entirely. Direct forms render video errors but omit the ID referenced by Django's generated aria-describedby. These are reproduced rendered-HTML defects, not inferred screenshot failures.

Valid test URL: https://www.youtube.com/watch?v=abcdefghijk (synthetic ID; no playback requested). Rejected URL: https://example.invalid/video. Each correction persisted the URL and read it back through direct edit; each removal cleared video_url and youtube_embed_url. Autosave accepts a video-only draft, keeps the same draft ID on update and retains an unfinished/invalid URL without producing an embed URL. This draft-preservation behavior is recorded, not classified as a defect; final form validation rejects the invalid URL.

## Next grouped work and limits

After browser control returns, collect four-width baselines for new/edit dashboard and direct forms, repair the three missing label associations plus error visibility/IDs, and verify combined-error correction, keyboard focus and save/readback. Include normal and error actual child ink/backing/font, local/document overflow and control overlap at320/390/768/1440. Inspect the video-containing reader/detail layouts and safe iframe keyboard entry/exit. Source ratio-16x9 markup is not measured containment or playback proof. Do not start another37-design tour.

The pending list-control draft still needs inspected screenshots and safe interactions before commit. No screenshot was captured for this video audit, no desktop change was made, and U07/full37/U01-U12 remain incomplete. Preserve U06/U11 core acceptance and previous bounded closures.

Durable evidence outside Git, relative to C:/Users/mario/Documents/Codex/2026-10-10/z:

- work/u07_video_audit.py: reproducible isolated probe, sets TEST.NAME=:memory: and asserts QA DB/mail configuration before running.
- work/u07_video_audit.json: route results and generated field attributes.
- work/u07-video-audit-suite.txt: final two-test output and results.

The test database was destroyed by the runner. Existing QA user2686/posts289-290 and browser/server cleanup remain separate pending work from the list-control pass; this audit neither used nor removed them.

## Local recovery follow-up, 2026-12-05

The actual newPostAutoDraftScript was executed with the existing Node test harness's form/storage adapters. Video entered alongside title/content survives account changes and reload; bound invalid retry takes precedence over an old local value/clear flag; removing the video while keeping text survives reload. Whitespace-only video creates no local draft.

A separate loss is reproduced: entering a video before any title/body does not survive reload. The same link is absent after an attempted navigation with required-field validation blocked in the adapter. Root cause: hasUsefulContent considers only title and body, although getFormDataForStorage includes video_url and the server autosave endpoint accepts a video-only draft. This is JavaScript execution evidence with adapters, not native browser validation or browser timer evidence.

Six focused probes on unchanged application source:4 pass,2 fail. A one-statement candidate extends hasUsefulContent to include a nonblank video_url. Applying that statement only to the in-memory script under test yields6 pass. The candidate is NOT applied to application files, NOT committed and NOT browser-accepted. It also makes video-only navigation reach existing required-field validation instead of treating the form as empty; verify this behavior natively along with reload after browser control returns. No layout or desktop change is claimed.

Additional durable artifacts under z/work:

- u07-video-local-audit.cjs: harness reads actual application script; QA_VIDEO_CANDIDATE=1 enables the single-statement in-memory replacement with an exact one-match assertion.
- u07-video-local-audit-suite.txt: unchanged-source result,4 pass/2 fail.
- u07-video-local-candidate-suite.txt: proposed-source result,6 pass.
- u07-video-draft-candidate.patch: unapplied candidate for the existing application template. Collect browser baseline before applying, integrate regression cases into the repository suite during repair, and complete the original paired-browser/full-suite gate.

This adds video-only local recovery to the grouped U07 repair queue alongside label/error associations. It does not reopen the previously accepted isolation of text-bearing drafts.

## Prepared video-field template candidate, 2026-12-06

The remaining label/error repair is now prepared separately as work/u07-video-form-candidate.patch, without modifying application templates. It adds for/id_for_label on the two dashboard labels and direct-edit label; all four forms receive one conditional error container whose ID matches the generated aria-describedby. Dashboard error containers display video errors even when an earlier field is also invalid. Existing error text/classes are retained; normal forms have no new error container. Layout preservation is not inferred from that markup fact.

The candidate was rendered through Django's in-memory template loader and the same isolated in-memory test DB. Two tests cover the four route subcases, correction/save/readback/removal and autosave. Explicit association/message assertions fail for all four original route subcases (2 tests,4 failures,3.293s), then pass for all four candidate route subcases (2 tests,0 failures,2.323s). Check clean; existing missing-staticfiles warning remains. Test DBs destroyed. The ordinary276-test suite has not been rerun because no candidate is applied to application files; full validation remains required when applying the grouped repair.

Durable work artifacts: u07_video_form_candidate.py, u07-video-form-before.json, u07-video-form-candidate.json, u07-video-form-before-suite.txt, u07-video-form-candidate-suite.txt, u07-video-form-candidate.patch. JSON records normalized source/candidate SHA256 values and generated field attributes. The patch generator preserves existing mixed line endings; git apply --check passes after artifact formatting correction. No patch was applied, no browser/viewport evidence was collected and no commit/push occurred.

Both video candidate patches are ready for the pending four-width baseline/application/verification pass after QA control is returned. The existing list-control draft and full37/U01-U12 acceptance scope remain unchanged.

## Video status transitions, 2026-12-06

Three additional server-only tests pass in3.103s with the unchanged application and an in-memory database; system check clean, existing missing-staticfiles warning remains. Both dashboard and direct creation schedule a post with video, body, category and tag. Dashboard trash/restore then preserves those values and the same post ID, changing scheduled -> deleted -> draft. Restore retains the old timestamp; an explicit draft save with the schedule field emptied clears it and stays a draft in both edit families. This records the actual timestamp behavior without assuming that restore clears it automatically.

Both edit families reject a date in the past, retain the bound video link and leave the saved title/body/status/video unchanged. Attempts to trash or restore another author's post leave that post unchanged. All fixtures were created in the disposable test DB, which the runner destroyed; no media or real QA fixture was used.

Durable evidence: z/work/u07_video_status_audit.py, u07_video_status_audit.json and u07-video-status-suite.txt. These are endpoint/persistence checks, not browser controls, confirmation/cancel, due-time publication execution or viewport acceptance. The remaining U07 status-specific browser interactions stay open. No application edit, candidate application or commit/push in this follow-up.
