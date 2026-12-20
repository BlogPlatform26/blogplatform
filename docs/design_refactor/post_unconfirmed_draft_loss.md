# U07 dashboard draft loss on an unsuccessful submission

Reproduced on 11d5d15 on 2026-12-20. The [verified repair](#verified-repair) below supersedes this baseline for the tested scenarios.

## Browser reproduction

In a hidden 390 by 900 viewport, a synthetic owner entered a title, CKEditor body and YouTube URL in the new post form. Reload restored all three. Enter on Spremi kao draft submitted once. A local QA handler returned HTTP 503 before Django could save the post. Following a test link back to the same new form yielded three empty fields. The in-memory database contained no matching post. The session was logged out, viewport reset, tab closed and server stopped. This covers an HTTP error before processing. A lost response after a successful write is a separate case.

## Cause and additional tests

The dashboard script in settings/_posts_tab.html removes the local draft during submit. Link navigation also sets a session flag which removes the author's current draft again on reopening. There is no confirmation of persistence. The template's input and editor change handlers save locally. No periodic server call was found in the tracked JS and HTML references to the autosave endpoint.

A Node probe used the template script and existing test adapters with shared local storage and separate session storage. Manual submission and link navigation each lost the original unsaved draft. An older tab navigating after a newer edit removed that edit. Reopening the older tab after a newer edit also removed it via the flag. These last cases are script evidence only.

## Next verification

Match successful saves to the specific local revision. Cover validation retry, declined requests, a newer revision in another tab, successful cleanup, and a return via browser history. Verify both the UI and saved record count. Preserve existing account separation and bound form priority.

Local evidence under z/work includes u07-retry-before.jsonl, u07-retry-baseline.json, u07-retry-probe.cjs and u07-retry-probe-before.txt. Four viewport baselines have no document overflow or overlapping submit actions. The 320 video input had one pixel of internal excess. Recheck it after changes. No app change or full suite in this reproduction.

## Verified repair

2026-12-20 on the worktree based on b8c14ce. Dashboard new posts now assign an opaque revision to each changed snapshot, including the video field. Identical blur events leave the stored revision alone. The server records only the last successful revision in the existing Django session after the post, tags and uploads have been processed. The next settings view clears a matching local copy. A tab-specific acknowledgement supports Back from the browser cache. Older per-author copies gain a revision on recovery. Unowned legacy copies remain untouched.

Editor changes attach when the compatibility wrapper is ready. Restoration no longer discards input during a fixed 300 ms interval. Bound form values continue to win on validation errors. The revision is independent of the post ID and grants no permissions.

### Browser and persistence

A fresh in-memory snapshot, local mail and a request allowlist kept the tests separate from persistent content. The hidden browser viewport was 390 by 900 for these interactions. The QA handler rejected attempts 1 and 3 before Django processed them. For attempt 8 it consumed a successful redirect and returned a synthetic HTTP 503 in its place. The database and browser agreed at the end.

| Attempt | Action | Observed outcome | Cumulative drafts |
|---|---|---|---|
| 1 | Save with Enter, reopen after 503 | Title, editor text and video URL recovered | 0 |
| 2 | Retry | One matching record, empty new form | 1 |
| 3 | Follow Skice, Back after 503 | All fields recovered, immediate body edit survived reload | 1 |
| 4 | Follow Skice in the older tab after another tab edited title and text | Older version stored on server, newer version reopened in both tabs | 2 |
| 5 | Save newer version, Back | Newer record stored separately, form empty | 3 |
| 6 | Invalid video URL | Alert and submitted fields retained | 3 |
| 7 | Correct video and save | One additional record, empty new form | 4 |
| 8 | Suppress redirect after write, reopen then follow Skice | Empty new form, fifth record listed once | 5 |

The link-triggered baseline also lost all three fields before the change. The final server log records five distinct synthetic titles with the expected body and video. Logout, closing all test tabs, resetting the viewport and stopping the servers completed. A 390 px viewport crop of the recovered body was inspected. No screenshot was exported.

### Layout and tests

The 320, 390, 768 and 1440 by 900 measurements matched exactly before and after the repair for the form, title, editor, paragraph, video field and both submit controls. Document excess and submit overlap were zero. Widths, heights, local excess, fonts, actual text fill and backing matched in all 28 pairs. Fields use #212529 on white and the paragraph uses black on white. The two buttons use white on #0d6efd and #6c757d. The single-line video input retained 1 px of internal scroll width at 320. Other sampled excess was zero. Desktop submit controls retained their 31 px height. No desktop styling changed.

System check passed, migration check found no changes, 324 Django tests passed in 96.180 seconds and 16 Node tests passed. The existing staticfiles directory warning remains. Four previously failing script scenarios returned the expected original or newer copy.

Local files under z/work use the prefix u07-retry-. See before.jsonl, link-before.jsonl, baseline.json, session-after.jsonl, comparison.json, probe.cjs, probe-before.txt, probe-after.txt, check.txt, migrations.txt, node.txt and suite.txt. The earlier after.jsonl belongs to an intermediate implementation.

### Limits

The dashboard uses event-driven local storage and submission on eligible link clicks. The server autosave endpoint has separate tests. These results cover a rejected request and a lost redirect followed by reopening settings in the same session. They do not establish idempotency for arbitrary repeated POSTs, simultaneous saves, recovery after session expiry, unavailable storage or file attachment restoration. Only the latest local edit per author is retained. The complete U07 and design matrix remain open.
