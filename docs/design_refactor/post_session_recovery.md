# U07 editor recovery after session expiry

2026-12-20. Base 809461f. The local handler expired the active synthetic Django session in memory immediately before processing each draft POST. The browser followed the regular login redirect with the form URL in next. No expiry simulation code is part of the application.

## What changed

Previously all four logins went home. Reopening standalone creation yielded a blank form. Both edit forms showed only the old saved values. Only dashboard creation restored the new title, body and video.

Login now recognizes the four canonical editor destinations, rebuilds a local GET and checks ownership for edits. Unknown destinations still go home. No submission is replayed. Dashboard creation retains its existing per-author local draft. The other three forms snapshot the attempted submission in sessionStorage by account, form and post. The author can restore the text or discard that copy. Bound validation errors take priority. Files, delete flags, CSRF fields and submit actions are excluded.

The server keeps the last eight successful revision IDs in the login session. Receipt processing removes matching copies for that author in the current tab. The revision is only a cleanup marker. If storage is unavailable, submission still works without this recovery option. Closing the tab, losing the receipt before it is read, simultaneous writes and changes made without attempting a submission are outside this guarantee.

## Browser results

All four expiries at 390 by 900 returned to the matching form after login. Reopening did not write a post. The first three rows used Shift+Tab and Enter on Vrati unos. Focus returned to the title. The dashboard new form restored automatically. Each retry used a different synthetic title to distinguish it from the expired request.

| Editor | Retry width | Confirmed result |
| --- | --- | --- |
| Standalone new | 320 | Draft 315 created once. After logout and login the new form was empty with no stale prompt |
| Standalone edit | 390 | Draft 314 updated. Title, editor body, tags and video returned |
| Dashboard edit | 320 | Same draft 314 updated, original main and two gallery items retained |
| Dashboard new | 390 | Draft 316 created once. Next form empty |

A fifth expiry on standalone edit exercised Odbaci kopiju at 320. Tab reached it with a solid 2 px #084298 outline. Enter returned focus to title. Reload retained the dashboard edit and no prompt. Inspected the focused dashboard recovery panel in a 320 px viewport crop.

## Layout and checks

16 pairs at 320, 390, 768 and 1440 by 900. With the line spacing select visible, all 216 existing sampled rows matched exactly for rectangles, local overflow, font, actual text fill and backing. No document or sampled local excess or control intersection. Earlier sampling before the toolbar finished loading reproduced the transient 52 px phone height difference and 8–9 px desktop differences. Use the spacing select as the readiness check.

The recovery choice intentionally adds a panel only for an unconfirmed submission, including desktop. All 12 panel samples contained their text and controls with no overlap. Buttons measured 96 and 124 px wide by 48 px through tablet and 37 px on desktop. Text was 16 px #495057 on #fcfcfd, restore white on #0d6efd, discard #212529 on #fcfcfd. Login return behavior changes at every width.

36 targeted tests, 346 Django tests in 112.393 seconds and 19 Node tests passed. System check and migration dry run clean. In-memory database and file storage, locmem email, port 8017. Logged out, reset viewport, closed hidden tabs and stopped test servers.

Local evidence under `z/work/u07-expiry-` includes `before.jsonl`, `after.jsonl` (intermediate), `final.jsonl`, `comparison.json` (transcribed browser results), `red.txt`, `targeted.txt`, `check.txt`, `migrations.txt`, `node.txt` and `suite.txt`.
