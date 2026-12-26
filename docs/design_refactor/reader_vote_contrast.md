# U05 poll and quiz readability

2026-12-26 against 2312e22. The muted poll count blended into dark cards. Some authors could also lose option text, guest prompts and submit labels after changing the content background or body text. The counter now follows the post ink. The correct answer uses dark green on a pale green backing. Custom Simple and Studio forms, prompts and results use the existing reader palette. Inverting the button colors now happens immediately because a fade briefly dropped Studio to 3.59. These visual and keyboard focus changes intentionally include desktop.

## Browser comparison

The hidden browser rendered 36 Django responses per build at 320, 390, 768 and 1440 by 900 CSS px. Each design had guest, owner and previously voting reader views of the blog list and both detail pages. The fixture used 80 consecutive W characters, a poll with one vote and a wrong quiz answer. Simple Image used #14283b and #ecf4ff. Studio used #ecf4ff body text over its factory surface.

| Sample | Before | After |
| --- | ---: | ---: |
| Dark poll count | 1.1538 | 18.8831 |
| Simple Image poll count | 1.0214 | 13.5711 |
| Simple Image submit | 1.0258 | 13.5711 |
| Studio option text | 1.0460 | 9.3928 |
| Lowest correct answer label | 3.3192 | 7.2149 |

Measured computed text fill on actual descendants, compositing transparency to the opaque backing. Of 672 paired text samples, 176 fell below 4.5 initially and zero after. All measured positions, sizes, font families, weights and font sizes matched. No document or sampled local horizontal excess, adjacent option, form row or percentage intersections on either build.

- All 32 owner detail cases selected the long label, changed to the second radio with ArrowDown and reached the submit button with Tab. Both keyboard stops matched focus-visible. Submit height reached 48 through tablet. Inspected 390 px crops of the focused Simple Image button and Dark results.
- After removing the transition, remeasured the 24 affected custom owner views. Both buttons at 1440 retained 13.5711 on Simple Image and 5.5302 on Studio while hovered and held down. Tab then Shift+Tab restored the guest login outline in eight detail checks at 390.
- These local GET copies disabled navigation and submission. The Django client logged out both users and rolled back the in-memory data. The [earlier live vote checks](reader_votes_and_restrictions.md) cover persistence and restrictions. Together with [comments and likes](reader_comment_actions.md) and [long content](comment_word_focus.md), these meet the representative U05 requirements. Other designs, custom colors and interaction variants remain open.

Three targeted tests, 374 Django tests in 192.546 s and 20 Node tests passed. Django check and migration dry run clean. Existing missing collected staticfiles warning. Port 8017 verified free, viewport reset and measurement tabs closed. One temporary connection error tab could not be closed manually. Local z/work/u05-vote-colors-{before,after,comparison}.json contains the server records and transcribed browser aggregates. See u05-vote-colors-final-{targeted,check,migrations,node,suite}.txt for the final run.
