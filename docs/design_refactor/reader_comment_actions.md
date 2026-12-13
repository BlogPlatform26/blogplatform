# Reader comments and likes | 2026-12-13

## What the reader can do

On Default, a signed-in reader can now reach their own edit and delete buttons with Tab from the comments link. Previously the desktop group used hidden visibility, so Tab skipped both. At 1440 the ninth Tab from the top reached Edit without hover. Enter focused the field. After replacing the text, two Tabs and Enter on Cancel restored the original value and the opener's focus. Enter again showed the original text. The delete action was never activated.

The list now uses the same liked state for its wording and bold style. At 390 liking on detail changed the count from 0 to 1. Following the author led to the blog list where the previous text incorrectly offered another like. After the fix the list showed the unlike action at all four widths. Removing the like on the list persisted on detail. At 320 Tab and Enter on the profile menu stopped following. The reader returned to a Follow button with zero followers. Escape returned focus to the menu trigger in a separate check.

Clearing the inline edit at 390 kept focus on the required field. Spaces alone produced the server error on a separate page. Its new Cancel link returned to the original comment anchor using three Tabs and Enter at 320. Each comment now has a single anchor. The error page no longer offers the ineffective anonymous checkbox. A Django regression verifies that the author of an anonymous comment retains anonymity after correction and that another account cannot edit it.

Saving a 90-character unbroken word returned to the edited comment. Its text wrapped at every width, just as on the baseline. Adding another comment at 390 after reload took the count to two and returned to the second anchor.

## Measurements

IAB, CSS viewport height 900, synthetic Default post and reader. Baseline 28d8e3a. Compared normal and inline edit detail, invalid standalone edit and active list at each width. Active list wording and the menu focus inset were paired against their respective intermediate builds. Inspected viewport captures and comment crops in the browser tool. No exported screenshot files.

| Width | Edit and delete side | Save and cancel height | Follow height | Inline field width | Error page overflow, document / local |
| --- | --- | --- | --- | --- | --- |
| 320 | 44 to 48 | 30.33 to 48 | 30.33 to 48 | 149.33 | 2 / 10 to 0 / 0 |
| 390 | 44 to 48 | 30.33 to 48 | 30.33 to 48 | 219.33 | 0 / 0 |
| 768 | 34 to 48 | 30.33 to 48 | 30.33 to 48 | 398.75 to 476.75 | 0 / 0 |
| 1440 | 34 | 30.33 | 30.33 | 414.67 | 0 / 0 |

Like, comments and submit grew from 44 to 48 high on phones and tablet. At 768 the actions move above the comment and both input fonts grow from 12 to 16. The profile menu trigger grew from 34 to 48 square on these widths. The first menu item starts at x 0.67 at 320. Insetting its focus outline by 4 keeps the left edge visible. The menu row remained 218.67 wide, 48 high through tablet and 32 high on desktop. Final sampled document and local horizontal excess were zero. No measured control intersections.

| Text | Effective backing | Before | After |
| --- | --- | --- | --- |
| Cancel at 320 and 390 | 8% foreground tint over white, now white | 4.034 | 10.307 |
| Default timestamp at 768 and 1440 | White, previously 78% text opacity | 2.842 | 7.807 |
| Submit | Blue over white, now solid blue | 4.495 | 5.169 |
| Like text and thumb | White | 5.782 | 5.782 |

Ratios use measured text fill, alpha and backing. The unchanged post icons and wording use #7a2cff. The inline text uses #111827. Intentional desktop changes include clearer colors and keyboard focus, the corrected active list label growing from 133.83 to 156.96 wide, and the standalone correction page with 16 px input and 48 px actions. Normal and open detail controls kept their measured dimensions at 1440.

## U07 follow-up

At 390 the final paragraph after Ctrl+End briefly ended at y 907.11 while the viewport was still moving. After settling it occupied 667.11 to 697.11. The caret was visible. The editor measured 303 client and scroll width. No change was needed. A separate new dashboard post recovered title, bold content and disabled comments on reload. Saving once increased drafts from one to two and reopening New showed a clean form with comments enabled. This covers local recovery. Server autosave was exercised separately in [list formatting](post_list_markers.md).

## Scope and evidence

Django check clean, no migration changes, 290 tests passed in 73.705 s and 12 Node tests passed. The test run warned about the absent collected staticfiles directory. The local browser served the actual styles. The test accounts, three posts, two comments and associated synthetic records were removed after logout. The existing named owner and audit history were preserved.

Local z/work/u05-reader- files include fixture, before, after, comparison and cleanup JSON plus Node and final check, migrations and suite logs. JSON measurements are transcribed from the browser session. Keep U05 open for restriction, blocking, quiz and poll persistence, remaining role differences and design-specific risks. These samples do not certify every custom palette, device, timing case or design.
