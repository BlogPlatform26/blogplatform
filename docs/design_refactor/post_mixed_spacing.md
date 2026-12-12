# U07 mixed line spacing and long draft | 2026-12-12

The shared post control used to read only the first selected block. With a centered heading at 2, a paragraph at 1.15 and inherited spacing elsewhere, Ctrl+A showed 2. Shift+Tab and typing 2 consequently applied 2.5 in both edit forms at 390. A disabled hidden option now shows Razni for mixed blocks. Selecting a real value applies it to the whole selection. Inherited spacing remains distinct from explicit 1.5.

Compared 04cf392 templates loaded in memory against final files on a restarted server. Each dashboard and standalone edit width loaded separately to avoid transient sticky toolbar geometry on resize. The 5542-character HTML fixture had 45 top-level elements including a 180-character word and 40 numbered text paragraphs.

| Width | Standalone editor width / height | Dashboard editor width / height | Select |
| --- | --- | --- | --- |
| 320 | 219.33 / 5688.39 | 243.33 / 4735.14 | 72 x 48 |
| 390 | 289.33 / 4690.45 | 313.33 / 3760.45 | 72 x 48 |
| 768 | 242.71 / 4746.82 | 691.33 / 2747.32 | 72 x 48 |
| 1440 | 562.67 / 2781.84 | 1244.60 / 1805.34 | 72 x 30 |

All 104 paired sample rectangles (rounded to 0.01 px), fonts, ink, WebKit text fill, fill, opacity and backing stacks matched. Zero document and sampled horizontal excess and no select intersections with toolbar buttons or labels. The 14 px #111827 select on white retained its 2.667 px #084298 focus outline. End padding intentionally changed from 8 to 6 px including desktop to keep the new label from widening the control to 73.33 px. Reviewed four focused IAB viewport captures in output at 900 CSS px height, standalone 320/390 and dashboard 768/1440, with phone and tablet scrolled. All four centers hit the control. No PNG exports.

At 390 the final standalone key 2 set the heading and 45 paragraphs including list items to 2. Undo restored Razni and the original spacing. Redo restored 2. Saved as draft and reopened on dashboard. Appending text at the end and saving back preserved alignment, spacing, bold, local link, author red and final marker. No general author color contrast claim. Ctrl+End left the standalone last block bottom at 907.11 in a 900 viewport, dashboard at 887 after typing. Check caret clearance separately.

Open regression: lower-roman became decimal on the first save. The stored ordered list lost its style. Calling sanitize_post_html on just that list reproduced the loss. Four standalone readbacks showed decimal. Address supported list styles next with narrow validation and new paired checks. Remaining autosave and broader acceptance stay open.

282 Django tests in 60.666 s, 12 Node tests, clean check, no migrations. Logout, guest, viewport reset, tab closed and port 8017 free. Removed only temporary 2694, profile, account status and draft 302. Owner 2673 retained. Local z/work/u07-mixed-{fixture,before,after,comparison,cleanup}.json includes transcribed browser summaries and stored HTML. Full node arrays were session-only. Logs under u07-mixed-node.txt and u07-mixed-final-{check,migrations,suite}.txt.
