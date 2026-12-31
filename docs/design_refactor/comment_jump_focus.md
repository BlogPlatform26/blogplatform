# Moving keyboard focus into the comments

2026-12-31. U05, baseline 7a52ec5. The detail link scrolled the discussion up but left keyboard focus on the link above the visible area. Enter now moves focus to the existing comments heading and reveals it immediately with 8 px of clearance. The heading has tabindex -1 on detail only. It adds no stop to the ordinary Tab sequence. A pointer click keeps smooth scrolling unless the user prefers reduced motion. Modified clicks retain browser handling.

## Browser evidence

Four comments per article, including an 85-character token. Each guest saw a Like button, an existing count of one and registration guidance. Each restricted reader had already liked the article before the restriction and saw a static count and restriction notice. Neither role saw a new comment field. In-memory Django snapshots used a read-only source copy of the isolated QA database. Logged out and rolled back before serving local GET routes. Restarted the server after changing templates.

Starting from Like for guests or the byline link for restricted readers, Tab reached Comments. After Enter and settled scrolling, the vertical coordinates below are the focused element's bounds in a 900 CSS px viewport.

| Width | Detail fixtures | Focus before | Focus after |
| --- | --- | --- | --- |
| 320 | Ponoćna guest, Jedro restricted | −103 to −55 and −104 to −56 | 8 to 27 |
| 390 | Both roles on all seven designs below | −103 to −55 or −104 to −56 | 8 to 27 |
| 768 | Ponoćna guest, Jedro restricted | −103 to −55 and −104 to −56 | 8 to 27 |
| 1440 | Ponoćna guest, Jedro restricted | 36 to 61 and 44 to 72 | 116 to 135 and 126 to 145 |

- Offscreen focus dropped from 18 of 20 to zero. All 20 headings matched focus-visible, showed a solid 2.667 px blue outline and passed the center hit test. Tab continued to a comment author in all 20. Inspected the scrolled Ponoćna 320 crop before and after. Shift+Tab from the heading returned to Comments at y426–474.
- The intentional desktop change is the focus destination and visible keyboard outline. Pointer clicks on both 1440 fixtures focused the headings without the keyboard ring. Both 390 list controls tested separately (Ponoćna guest and Jedro restricted) reached their canonical article and #comments-detail at y0 via Tab and Enter.
- Four states per detail fixture (rest, link focus, Enter, next Tab) and five elements (views, like/count, Comments, heading, notice) gave 400 paired measurements. Text fill, icon pseudo-element fill, backing layers, font size and document rectangles rounded to 0.01 px matched. No positive page, action row or sampled local horizontal excess, or sampled intersections over 1 px.

## Role comparison

At 390 the lower of resting like text and thumb contrast was the same for guest and restricted reader on Ponoćna elegancija (14.493), Ružičasti vrt (9.207), Staza prema vrhovima (12.134), Mistično jezero (13.136), Jedro u suton (11.573) and Nebeska klasika (6.789). Stara aleja measured 13.075 for the guest and 11.919 for the restricted reader. The Comments link and icon reached at least 6.789. Compare the [signed-in controls](photo_reader_action_states.md).

The lowest Ponoćna notice estimate of 3.688 assumes an entirely white layer under the tinted card and omits the actual dark overlay. The [factory composition](midnight_notice_contrast.md) gives 4.704 with the observed #b5bdd0 notice and original tint. No claim for replacement photos, physical touch, reduced-motion emulation, modified-click navigation or live submissions.

## Validation

Closed hidden tabs, reset the viewport and verified port 8017 free. The local z/work/role-7a52ec5- prefix covers routes.json, after.json, comparison.json (transcribed browser aggregates) and targeted, check, migrations, node and suite logs.

32 targeted tests, 426 full Django tests in 274.201 seconds and 42 Node tests passed. Django check and the migration dry run passed. Existing warning about the missing collected staticfiles directory. The new Django test covers the detail heading, list exclusion and shared focus hooks on three designs. The browser comparison verifies actual activation.
