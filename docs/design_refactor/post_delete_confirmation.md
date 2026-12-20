# U07 and U05 deletion confirmations

2026-12-20. The standalone post and comment confirmations now share a mobile viewport, a wrapping preview and two separated controls. The label makes permanent deletion explicit. The first Tab stop is Odustani. Existing ownership checks, CSRF and deletion actions stay in place.

## Browser evidence

Two fresh local servers used in-memory snapshots of the synthetic QA database, locmem mail and a request allowlist. Only login and logout accepted POST. The fixtures included a draft title with 180 consecutive X characters and a comment with 184 consecutive W characters. The hidden browser viewport was 900 CSS px tall.

| Width | Excess document width before, post / comment | Excess preview width before, post / comment | Both after, document and preview | Cancel / delete height after |
|---|---|---|---|---|
| 320 | 2121 / 2467 | 2129 / 2475 | 0 | 48 / 48 |
| 390 | 2051 / 2397 | 2059 / 2405 | 0 | 48 / 48 |
| 768 | 1673 / 2019 | 1681 / 2027 | 0 | 48 / 48 |
| 1440 | 1001 / 1347 | 1009 / 1355 | 0 | 48 / 48 |

The desktop changes on these two standalone screens are intentional. The prior default serif document and 13.33 px Arial button now use the edit-comment pattern with a centered 36 rem column, 16 px system font and 24 px heading. The old 58 by 17 px link touched the 72 by 21 px button. Rounded new targets are 94 by 48 and 118 by 48 with a 12 px gap. No sampled container overflow or control overlap remained. Both controls showed focus-visible on Tab in all eight samples. The 320 px viewport crops showed the complete previews and focused buttons.

Measured text fill and backing were #172033 on #f1f5f9 for the preview (14.850), #172033 on white for the question (16.268), #184bb4 on white for cancel (7.765) and white on #a71d2a for delete (7.363).

Before the change, Enter on Odustani for draft 314 returned a public 404 at 320. Afterward the draft returned to its filtered list and the comment to the published post with #comment-67 at all four widths. At 320 the fragment matched a rendered target and the comment remained visible in the document. Scheduled, trashed and published posts returned to their matching lists or canonical detail at 320. The four statuses and comment survived the checks. A separate scheduled fixture due at 45 seconds was still scheduled at 41 seconds and published by 54.5 seconds. This records the observed transition only.

## Verification and limits

Both sessions logged out, reset the viewport and closed the tab. Both servers stopped. No browser deletion was submitted. Django tests cover escaped previews, destinations, a withdrawn post, guest redirects and wrong-owner GET and POST denial. The check and migration dry run passed, as did 322 Django tests in 112.812 seconds and 12 Node tests. The existing missing staticfiles directory warning remains.

Local evidence under z/work includes u07-confirm-before.jsonl, u07-confirm-after.jsonl, transcribed u07-confirm-comparison.json and u07-confirm-{check,migrations,node,suite}.txt. [Dashboard status and trash](post_trash_status.md) and [list title navigation](post_list_containment_filters.md) retain their own coverage. Direct authoring, autosave timing, cross-tab and network recovery and the wider reader and design matrix remain open.
