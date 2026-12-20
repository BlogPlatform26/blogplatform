# U07 dashboard draft loss on an unsuccessful submission

Reproduced on 11d5d15 on 2026-12-20. This is an open data-loss defect.

## Browser reproduction

In a hidden 390 by 900 viewport, a synthetic owner entered a title, CKEditor body and YouTube URL in the new post form. Reload restored all three. Enter on Spremi kao draft submitted once. A local QA handler returned HTTP 503 before Django could save the post. Following a test link back to the same new form yielded three empty fields. The in-memory database contained no matching post. The session was logged out, viewport reset, tab closed and server stopped. This covers an HTTP error before processing. A lost response after a successful write is a separate case.

## Cause and additional tests

The dashboard script in settings/_posts_tab.html removes the local draft during submit. Link navigation also sets a session flag which removes the author's current draft again on reopening. There is no confirmation of persistence. The template's input and editor change handlers save locally. No periodic server call was found in the tracked JS and HTML references to the autosave endpoint.

A Node probe used the template script and existing test adapters with shared local storage and separate session storage. Manual submission and link navigation each lost the original unsaved draft. An older tab navigating after a newer edit removed that edit. Reopening the older tab after a newer edit also removed it via the flag. These last cases are script evidence only.

## Next verification

Match successful saves to the specific local revision. Cover validation retry, declined requests, a newer revision in another tab, successful cleanup, and a return via browser history. Verify both the UI and saved record count. Preserve existing account separation and bound form priority.

Local evidence under z/work includes u07-retry-before.jsonl, u07-retry-baseline.json, u07-retry-probe.cjs and u07-retry-probe-before.txt. Four viewport baselines have no document overflow or overlapping submit actions. The 320 video input had one pixel of internal excess. Recheck it after changes. No app change or full suite in this reproduction.
