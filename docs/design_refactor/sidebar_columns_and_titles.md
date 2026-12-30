# Sidebar width and long titles on Default, Classic and Dark

The right user box kept its full 260 px width when the profile and column became narrower. At 992 it extended 52.73 px beyond its parent and added 14 px of document scrolling. It now fits the 207.27 px space. Left and right user boxes can wrap unbroken text. Keyboard focus on their links uses the link color with an underline. Long Default post titles can wrap before reaching the date. All six templates share the rule.

## Paired browser checks on 2026-12-30

Used signed-in synthetic blog lists and details on Default, Classic, Dark and their right variants. Each had two user boxes, one per side, and a title ending in an unbroken 30-character token. Two additional fixtures on Default and Classic Right included extra boxes with 75-character headings, 120-character words and 72-character links. Compared 320, 390, 768, 992 and 1440 by 900, plus a second 992 pass forcing the coarse pointer media condition in memory. This gives 96 pairs.

| Measurement | Before | After |
| --- | ---: | ---: |
| Documents with horizontal excess | 36 | 0 |
| Views with local overflow in a box or its contents | 24 | 0 |
| Views with title text extending into date space | 20 | 0 |
| Views with boxes extending past the parent edge | 24 | 0 |
| Visible focus within viewport width without horizontal page scroll | 14 of 20 | 20 of 20 |

The title check compares the text scroll extent with the date rectangle on overlapping rows. Inspected the collision at 992 and the corrected layout at 992 and 320. The 320 scrolled viewport showed the entire outlined multiline link. Tab and Shift+Tab moved between right-side links on both long fixtures at each ordinary width. No overlap between measured post, calendar, archive, profile and box rectangles. All 1,584 paired element readings retained their computed fill, background layers, opacity, font family, size and weight. The ordinary 1440 layouts matched. Long boxes intentionally grow vertically on desktop. At 992 the Default title grew from 56.63 to 84.94 px without moving the date.

Restarted the local QA server after editing. Django sessions logged out and fixtures rolled back before serving GET snapshots. Closed hidden tabs, reset the viewport and verified port 8017 free. Evidence in z/work/column-panels-{before,after,comparison}.json and column-panels-verified-{targeted,check,migrations,node,suite}.txt. 38 targeted and 42 Node tests passed. System check and dry-run migration check passed. All 419 Django tests passed in 131.157 seconds. Existing staticfiles directory warning.

This covers text and links. Wider embedded elements, user-defined formatting, other design families and physical input remain separate.
