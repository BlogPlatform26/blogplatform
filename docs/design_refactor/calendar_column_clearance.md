# Calendar and archive clearance beside posts

2026-12-21, baseline 701af18. On Default, Dark and Classic the 25% left column at 992 px gave a fixed 260 px calendar and archive too little space. Both intruded into the post even though the document fitted. The row now uses available outer space up to 1210 px, reserves the sidebar width plus the Bootstrap gutter and lets the reading column fill the balance. This intentionally moves columns on landscape tablets and smaller desktops from 992 through 1329.98 px. At 1330 px the existing outer constraint reaches 1210 px.

## Paired browser evidence

Hidden browser, 900 px high, list and post detail with an authenticated reader, one editable comment and a published post on today's date. Django rendered GET snapshots from an in-memory backup of the synthetic database. The harness gave the like button initial focus and disallowed submissions. Templates were reloaded by restarting the server. No user uploads or external mail. The 992 px Default visual check was a 992 × 700 crop from the top of the document.

| Viewport width | Overlap before | Overlap after | Default article width before → after |
| --- | ---: | ---: | ---: |
| 992 | 42.90 | 0 | 362.21 → 361.81 |
| 1024 | 35.31 | 0 | 377.39 → 384.58 |
| 1100 | 17.30 | 0 | 413.41 → 438.61 |
| 1152 | 4.98 | 0 | 438.05 → 475.58 |
| 1172 | 0.24 | 0 | 447.53 → 489.80 |
| 1173 | 0 | 0 | 448.17 → 490.75 |
| 1280 | 0 | 0 | 498.73 → 523.73 |
| 1330 | 0 | 0 | 522.43 → 522.43 |
| 1440 | 0 | 0 | 576 → 576 |

Also checked 320, 390, 768, 991, 1200 and 1329. The three right variants were controls at 320, 390, 768, 992, 1024 and 1440. Across 126 pairs, 30 sidebar/post overlaps fell to zero. The new calendar gap rounded to 36 px in the affected range. No document or sampled local horizontal excess on either pass. The 72 pairs outside the rule retained static geometry within 0.001 px.

Compared computed fonts, text fill, color and background layers for the row, post, calendar, title, linked day, month arrow, archive, archive link, profile, comment body and action icons including pseudo-elements. All fonts matched. Only the pencil differed during its 140 ms transition in 45 samples. A separate comparison with and without the new rule checked return focus after cancellation at the final transform and parent opacity. All 18 pairs matched across three designs at 320, 390, 768, 992, 1024 and 1440. Default detail on all six widths also retained visible keyboard focus from Edit through the textarea, Save and Cancel back to Edit. No changes were submitted.

## Checks and boundaries

3 targeted tests, 354 Django tests in 119.953 s and 19 Node tests passed. Django check and migration dry run clean. QA clients logged out, temporary transactions rolled back, viewport reset, tab closed and servers stopped. Local evidence in z/work/core-columns-comparison.json, core-columns-paired-{before,after,settle}.json and core-columns-{targeted,check,migrations,node,suite}.txt.

This closes the observed factory column clash. Custom content, pointer states, other desktop targets and remaining design and journey checks stay open.
