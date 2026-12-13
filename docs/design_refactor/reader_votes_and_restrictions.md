# U05 votes and account controls | 2026-12-13

Default blog, two temporary accounts, published poll and quiz. Each had a short choice and a word of 80 consecutive W characters. Baseline 7cb4272. IAB 2, tab 11, viewport height 900 CSS px. Inspected 390 px crops of the long option, focused submit button, quiz readback and security settings in the browser session. No image files exported.

## Measured overflow in CSS pixels

| Width | Each form before | Poll results before | Quiz results before | All four after |
| --- | ---: | ---: | ---: | ---: |
| 320 | 999 | 1016 | 1007 | 0 |
| 390 | 929 | 946 | 937 | 0 |
| 768 | 672 | 689 | 680 | 0 |
| 1440 | 656 | 673 | 664 | 0 |

Document width alone missed the original problem. Both forms had zero document overflow even as the long label extended beyond its card. The long label was 1208.13 wide and could not be clicked at its centre on the phone. It now wraps within 216.67, 286.67, 544.08 and 552 px respectively. No measured option or result intersections after the fix. Percentages retain their own space.

At 320, 390 and 768 the short labels increased from 24 to 48 high. Submit buttons grew from 37.33 to 48. At 1440 the short label and submit dimensions are unchanged. Intentional desktop changes include wrapping oversized options, keyboard focus, readable selected-answer text and the restriction control color. Missing votes now invoke required-field validation. Poll bars expose their option and numeric value.

| Measured foreground and backing | Before | After |
| --- | ---: | ---: |
| Selected quiz answer, 16 px Arial, cyan on white to #075985 on #e0f2fe | 1.958 | 6.591 |
| Remove restriction, 14 px system UI, yellow to #784700 on white | 1.630 | 7.778 |
| Unblock, 14 px system UI, #dc3545 on white | 4.528 | 4.528 |
| Submit, 16 px Arial, #7a2cff on white | 5.782 | 5.782 |

Choice labels retained #1f2937 on white. At 390 Tab to the submit button changed from no visible outline or shadow to a measured 2.67 px dark outline and white halo. The two account buttons retained widths of 131.31 and 81.69. Heights grew from 30.33 to 48 through tablet, staying at 30.33 on desktop. Their cards had no local or document overflow or identity overlap.

## Interactions and return paths

- At 390 the long poll choice could be selected via its label. Tab and Enter opened the result. The short quiz answer showed incorrect and identified the chosen and correct options. Revisiting the list retained one vote at 100% and the quiz selection. The database confirmed the selected options. Logout exposed sign-in links for both.
- Restriction leaves reading available. A subsequent block replaced the restriction and redirected the blog to home. Before the fix a direct post link still showed the poll, like and comment controls. It now follows the same bilateral block rule before canonical redirects, view counting or comment creation. This changes access for signed-in blocked pairs on every width. Guest policy is unchanged.
- Confirming Unblock in settings restored access. Applying a restriction again and confirming its removal cleared the list. The two test users had no remaining relationship, follows or likes before cleanup.
- Django tests cover the reverse role, restricted reading, denied comments, unblocking, guest and owner forms and repeat submissions preserving the first answer. The owner form check is server-side. The browser exercised the signed-in reader and guest. Simultaneous voting, other palettes and all role variants on physical devices are outside this sample.

Django check clean, no migration changes, 292 tests passed in 74.974 s and 12 Node tests passed. The existing missing collected staticfiles directory warning remains. QA styles were served. Test data removed after logout, viewport reset, tab closed and port 8017 verified free. Local z/work/u05-vote- files contain fixture, transcribed before/after, comparison and cleanup JSON plus Node and final check, migrations and suite logs.

Together with [reader comments and likes](reader_comment_actions.md) this covers the sampled Default interaction paths. Keep the broader matrix open.
