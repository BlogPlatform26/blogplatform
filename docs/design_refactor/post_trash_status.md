# U07 dashboard post status and trash

## 2026-12-12

Tested with a temporary author, category, two drafts and two trashed posts. The long title used "QA bin " followed by 156 unbroken X characters. The baseline was 7a63f4f. All measurements below are CSS pixels from paired 900 px high IAB viewports. Scrolled viewport captures were inspected in the browser output. No standalone PNG was exported.

## Layout and selection

| Width | Document excess before | Card / bulk / short / long excess before | Targets outside before | Year width before and after |
| --- | --- | --- | --- | --- |
| 320 | 1637 | 1638 / 1638 / 69 / 1638 | 4 | 127.67 to 127.67 |
| 390 | 1567 | 1568 / 1568 / 0 / 1568 | 3 | 162.67 to 162.67 |
| 768 | 1174 | 1174 / 1174 / 0 / 1174 | 2 | 53.22 to 114.44 |
| 1440 | 636 | 636 / 636 / 0 / 636 | 2 | 98.04 to 98.04 |

After the change all four widths had zero document and sampled local excess, zero targets outside and zero pairwise intersections. The bulk form now ends above the rows. The browser previously included the first restore field in that form along with both selections. Row choices now reference the bulk form explicitly and the individual actions use separate forms.

Selecting all and then filtering to "short" previously left hidden post 301 enabled and checked. It now becomes unchecked and disabled. An empty result disables both choices and the master. Enter on Clear restores both unchecked choices. The master reflects partial selection of visible rows.

On phones the title wraps above the actions. At 320, 390 and 768 all six buttons grew from 30.33 to 48 high. Each of the three 16 px checkboxes has a clickable label at least 48 by 48. At 320 Tab reached all nine controls with a 2 px solid #084298 outline offset by 2. Two lower controls were initially outside the viewport during smooth scrolling. The last control settled at y 819 to 867.

Desktop changes intentionally include wrapped titles, clickable labels, stronger outlines and colors. At 1440 the long row actions moved from x 1834.95 and 1950.26 to 1182.34 and 1297.66. Card geometry, button dimensions and the short row and bulk action positions stayed the same.

## Text and filter checks

Compared 14 trash nodes per width for family, size, weight, line height, color, actual text fill, fill, opacity, border and backing. The only style differences in this sample were button text and borders and checkbox borders. System UI button text stayed at 14 px, weight 400 and line height 21. Title and date stayed at 16/24 bold and 14/21 regular.

| Normal state | Bulk on #f8f9fa | Row on white |
| --- | --- | --- |
| Restore #0d6efd to #084298 | 4.270 to 8.882 | 4.501 to 9.362 |
| Delete #dc3545 to #a71d2a | 4.295 to 6.985 | 4.528 to 7.363 |

Checkbox border contrast on white rose from 1.302 to 4.689. Six filter controls retained sampled styles with Clear focus matched. At 768 to 1199 the year field takes one grid column from search. At 768 search narrowed from 175.67 to 114.44. The selected year 2026 cleared the 16 by 12 arrow inset 12 from the right with Prosinac selected. Additional widths 767, 992, 1199 and 1200 showed no overflow. The native OS option popup was outside this check.

## Dashboard actions at 390

- Scheduled 299 for 2027-12-26 14:35 local. Reopening the edit form showed the same value. Stored time was 13:35 UTC. Published 298 immediately with an empty date. Each landed in its matching list with zero document and card excess. Edit measured 50.78 by 48 and move to trash 126.35 by 48.
- The initial move confirmation proceeded before manual dismissal. After filtering to "QA now", select all included only 298. Bulk restore completed after the browser input timed out. Readback confirmed only 298 returned as a draft.
- Explicitly dismissed a separate move confirmation for 298. Focus stayed on the action and reload confirmed draft status. Filtered to "short" and restored 300 individually. Post 301 remained in trash.
- Verified all four bodies and statuses before removing temporary author 2693, its profile and account status, posts 298 to 301 and category 9. Owner 2673 was unchanged. Audit events 74 and 75 retained. Logged out, confirmed guest, reset the viewport, closed the QA tab and verified port 8017 free after shutdown.

Django check clean, no migration changes, 282 tests passed in 72.913 s. Two new tests cover form ownership and restoring only selected deleted posts belonging to the current author. Local evidence in z/work includes u07-status-{fixture,before,after,comparison,cleanup}.json and u07-status-final-{check,migrations,suite}.txt. Browser JSON contains transcribed measurements and comparisons. Full per-node arrays were session-only.

This covers the sampled dashboard transitions. Execution at the scheduled time, permanent deletion and standalone delete confirmation are unverified. Long content, mixed selections, advanced formatting persistence and remaining autosave cases stay open.
