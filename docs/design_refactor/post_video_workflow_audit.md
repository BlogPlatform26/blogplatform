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

## Applied video field/recovery repair, 2026-12-11

Both previously prepared candidates are now applied. Dashboard new/edit and direct edit video labels have explicit field associations; all four authoring forms expose video errors in one container matching aria-describedby, including combined title/video errors. A nonblank video now counts as useful local-draft content even before title/body entry. Required-field validation remains in effect; no form requirement was relaxed.

Before applying, actual browser video-only input followed by a separate reload lost the URL. After applying and restarting the own QA server, the URL survives reload; clicking the draft-list link keeps the new-form route, focuses required title and retains video. A second reload retains it too. At390, whitespace title plus invalid video and a synthetic body returns both errors while preserving input. Clicking the video label focuses its field. Correction saves post292; UI readback shows the exact title/body/video. Removing video through dashboard edit and saving keeps title/body and returns an empty video field on another UI readback.

Sixteen paired normal states cover dashboard new/edit and direct new/edit at320/390/768/1440, height900. Eight nodes per dashboard state and seven per direct state compare actual fonts, child foreground/fill/image, six ancestor backings and document-space rectangles. No property differences were reported (rectangle tolerance0.1px); document overflow0 throughout. The only local excess was unchanged text scrolling inside populated URL inputs: dashboard edit320=70px; direct edit320=94px/390=24px. It is not document overflow and is not reported as local0. Four scrolled invalid-form viewport screenshots were emitted and visually inspected at the same widths: message below the field/help, no observed overlap. Actual error child is rgb(220,53,69),11.2px; the immediate parent is transparent. No new numerical focus/contrast acceptance is inferred from these label-click views.

Normal desktop layout is unchanged. Intentional behavior at every width: label click focuses the field, errors are associated and dashboard errors add a visible message/vertical space, video-only local drafts persist. This closes the reproduced field association/error omission and video-only loss, not all video/editor behavior.

Validation: seven Node tests pass (two new regression cases),277 Django tests117.615s pass (one new test with four route subcases covering labels, combined-error associations, no invalid DB write, correction/readback/removal). System check clean; no migration changes. Existing missing-staticfiles warning remains. No repeated broad test run after these passing results. Raw files: `z/work/u07-video-repair-{check,migrations,suite}.txt`, `u07-video-repair-node.txt`, `u07-video-browser-{fixture,evidence,cleanup}.json`. Browser evidence JSON explicitly transcribes emitted comparison/interaction results. An inactivity reset discarded the full in-memory node arrays; no claim that those arrays or standalone screenshot files were retained. Inspected screenshots remain in the CUA tool output.

Cleanup verified: synthetic user2687/posts291-292 and their sole Profile/AccountStatus rows removed with exact guards; original owner2673 unchanged during cleanup. Logout showed guest links, viewport reset, IAB tab1 closed/browser2 empty, own73078 server stopped and8017 listener absent. No external video playback, media upload or other repository was used.

NEXT video iframe containment/focus and editor field targets/focus, native scheduled/trash/cancel flows, remaining autosave cases and full U01-U12/design matrix. Existing dashboard video field320 height30 and direct-edit height44 remain for the grouped control-target audit. U06/U11 core remain accepted; all37/U01-U12 remains incomplete.

## Reader video on the Default blog and post detail, 2026-12-12

Guest QA on 3176c7a used temporary author 2689 and published post 294.
Both the listing and the canonical detail use the selected design in this
checkout. Both rendered the same player through post_body.html. The other
post_detail.html template now shares the same video component but was not
a third live route.

### Mobile fit and keyboard access

The original 16 by 9 frame fit the column but cut off part of the focus
indicator on the narrow phone. [YouTube's embedded player guidance](https://developers.google.com/youtube/player_parameters)
specifies at least 200 by 200 CSS pixels. The shared player now keeps the
ratio above a 200 px height floor. A column narrower than 200 px shows a
wrapping YouTube link instead. The CSS hides the frame in that case and
does not prevent the browser from loading the embed.

| Viewport width | Player width | Height before | Height after | Shift below player |
| --- | --- | --- | --- | --- |
| 320 | 232.667 | 130.875 | 200 | +69.125 |
| 390 | 302.667 | 170.25 | 200 | +29.75 |
| 768 | 560.083 | 315.042 | 315.042 | 0 |
| 1440 | 576 | 324 | 324 | 0 |

All dimensions are CSS px. Both routes gave the same sizes. Eight pairs in
the in-app browser at 900 px viewport height showed zero document excess,
no frame ancestor excess over 1 px, and no overlap between the frame,
following body link, like button and comment link. The frame filled its
ratio box. Tablet and desktop sampled rectangles stayed unchanged.

Normal font, weight, text color and backing matched before and after.
The guest like button and comment link and their icon elements used
#7a2cff for color and text fill, opacity 1 over white, contrast 5.782 to 1.
The controls used Arial 16/24 and 14/21 px respectively at weight 400.
This measures host content. Player internals belong to YouTube.

The unavailable synthetic ID skipped directly between the heading link
and body link in the baseline. A public Google for Developers demo
(M7lc1UVf-VE) exposed seven keyboard stops. On each route and width,
Tab and Shift+Tab traversed all seven and exited back into the blog.
The host detected the active iframe while CSS focus-within alone stayed
false. Focus events now synchronize a visible 2 px #084298 outline with
a white separator around the frame, intentionally including desktop.
The ring was present on the first and last controls and cleared on exit
in all eight final cases. The preceding heading sometimes scrolled into
view after the first sample. A second 1440 check confirmed it was in view
on both routes. On the 390 listing, Enter started playback, time advanced
to 0:01 and K paused at 0:05, confirmed again at 0:05.

The first reload reused stale CSS, which showed both frame and link.
Versioning the stylesheet URL fixed this in the same browser. Inspected
scrolled in-app browser screenshots at all four widths are in CUA output
only. No separate PNG export. Additional 280/287/288 probes switched
from a 192.667 by 48 link to a 200 by 200 frame at 287. The link took
keyboard focus and Tab returned to the article. Its own excess was zero.
Document excess of 19/12/11 px at these extra widths remains open in the
left calendar column. These probes are below the 320 baseline.

### Verification and remaining scope

Django check clean, no migration changes, 278 tests passed in 78.526 s.
A regression test covers published listing and detail embeds, normalized
watch links and suppression for an invalid video host. The test runner
still warns about the missing collected staticfiles directory.

Local z/work/u07-frame-{fixture,before,after,comparison,cleanup}.json
records the fixture, transcribed CUA measurements and guarded cleanup.
Use u07-frame-final-{check,migrations,suite}.txt for the final build.
Guest tab closed and viewport reset. No account login, upload, publish
to a live site or change to the original owner. The QA server stopped,
port 8017 was free and only the temporary user, profile and post were removed.

Next cover populated and long category choices, CKEditor tools, native
publish/schedule/trash/cancel flows and outstanding autosave cases.
Other designs, interaction states and the full U07 journey remain open.
