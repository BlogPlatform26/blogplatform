# U07 repeated new post submissions

2026-12-22 against fc51713. Replaying a submission during a slow response could create a second post and a second set of images. Existing session receipts clean up browser copies after a save. Concurrent requests could both reach the database before either receipt was available.

## Change

Migration blog.0077_post_creation adds a claim unique to an author and creation key. Both new forms supply a key. The dashboard prefers its local draft revision across tabs. Standalone recovery restores the original creation key even though a retry gets a new session receipt. A keyed autosave also reserves the key on its first insert. Edits continue to use the existing version check.

The first writer inserts the claim before saving uploads and links it to the saved post in the same transaction. A rollback releases the claim. A competing form keeps the pending input, shows a focused warning and links to the author's saved version. It receives no success receipt. A conflicting keyed autosave without a draft ID returns HTTP 409. Distinct keys can save identical content.

## Verification

Separate test clients and database connections submitted pairs at a barrier on temporary SQLite copies. For each of standalone, dashboard and autosave, two same-key pairs and one independent pair were exercised before and after the change. All six repeated pairs went from two posts to one. All three independent pairs kept two. Body, video, tags, main image and gallery counts matched the route. In-memory files across the nine pairs went from 24 to 16. Form tests also cover validation, failed transactions, different authors, changed text, a draft followed by a publish attempt and updating by draft ID.

Hidden browser with signed-in synthetic responses at 320, 390, 768 and 1440 by 900 px. Compared the original templates and final forms after the spacing selector appeared. An early 52 px discrepancy at 320 disappeared once both standalone toolbars were ready. All 48 regular rectangles, child fills, background layers, opacity and fonts matched for form, title, editor, video and both submit controls. No document or local excess or control collisions. No change to ordinary desktop layout.

Inspected the 320 px standalone and scrolled dashboard warning viewports. The alert intentionally shifts fields down on all widths including desktop. All eight conflict views retained pending title, body and video. The single-line populated dashboard URL input had 1 px of internal scroll at 320. Other sampled excess and overlap were zero. Warning text was 16 px #664d03 on #fff3cd. The link was white on #212529 and 48 px high through tablet. Tab and Enter opened the original saved title and body from standalone 320 and 1440 and dashboard 390 and 768. Both focus rings were 2 px #084298. The server exercised POSTs separately from read-only browser snapshots. Test clients logged out and the browser viewport was reset, tab closed and server stopped.

## Scope

Legacy requests without a stable key cannot be correlated. An edit that generates a new local revision is a separate submission. A permanent post deletion removes its claim. The check does not compare post text, restore file inputs or cover other database engines. Wider journey and design work remains open.

Migration forward, reverse and forward again verified on a disposable copy. Applied only 0077 on the isolated synthetic QA database, retaining 77 users, 279 posts, zero gallery rows and 64 comments. No original or production migration. 37 targeted, 363 Django in 111.980 s and 20 Node tests passed. Django check and migration dry run clean. Local z/work evidence includes u07-new-{before,after}-race.json, u07-new-{render,migration,qa-schema}.json, post-creation-replay-comparison.json and u07-new-{targeted,check,migrations,node,suite}.txt.
