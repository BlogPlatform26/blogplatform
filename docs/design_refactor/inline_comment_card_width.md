# U05 inline comment editing

2026-12-16. Baseline a0b500a. On narrow phones the avatar and gap used 54 px beside the card. At 320 px on Svemirski horizont, Polarna svjetlost and Čarobna ljubičasta the first edit button started 10.33 px outside the card even though the document had no horizontal overflow. The textarea was only 78 px wide.

Through 576 px the shared comment row can wrap. The card requests at least 196 px, capped at the available width. When space runs out the card moves below the avatar. This can change mobile card heights and vertical positions.

| Inline field width in CSS px | 320 before | 320 after | 390 before | 390 after |
| --- | ---: | ---: | ---: | ---: |
| Svemirski, Polarna, Čarobna | 78 | 132 | 148 | 202 |
| Neonski grad | 92 | 146 | 162 | 216 |
| Kraljevska pozornica | 113.33 | 167.33 | 183.33 | 237.33 |

Mjesečev ples, Asfaltni plamen, Sjene ulice and Dimni akordi already stacked at those widths and retained their field widths. On Polarna at 768 the measured light fill #eefbff on a transparent textarea over 34% white on #4e7fbe gave 2.25 contrast. The solid #171323 field now gives 17.23. Svemirski and Neonski use the same backing to protect their light text from the underlying surface. These three background and border changes intentionally include desktop.

## Verification

The hidden browser compared nine designs at 320, 390, 768 and 1440 by 900. The reader opened their own inline edit with Enter in Django-rendered GET previews of post 126. Each design used a rolled-back in-memory QA transaction. All 36 edits focused the textarea visibly. No final document or local horizontal excess, control collisions or protruding edit buttons were measured. Positions and dimensions of all 90 sampled field, save, cancel, form and card boxes at 768 and 1440 matched. Font sizes and text fills matched across all pairs. Inspected Svemirski at 320 and Polarna at 768 before and after.

Tab reached Save then Cancel. Enter on Cancel hid the field, collapsed the opener and restored visible focus on Svemirski at 320, 390, 576 and 577, Polarna at 768 and Kraljevska at 1440. No saves or deletes were issued. Other designs, custom settings and desktop target sizes remain separate.

Django check and migration dry run passed, as did 315 Django tests in 71.459 seconds and 12 Node tests. The known absent staticfiles directory warning remains. QA sessions logged out, servers stopped, tabs closed and viewport reset. Local evidence includes z/work/u05-inline-edit-comparison.json and node, final-suite, final-check and final-migrations logs under that prefix.
