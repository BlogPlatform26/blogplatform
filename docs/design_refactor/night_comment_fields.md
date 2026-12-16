# U05 dark comment fields

2026-12-16. Baseline 9cf675a. These seven designs retain their light text colors. The new comment field uses solid #171323 and its placeholder inherits the text color at 80% opacity. The color changes include desktop.

## Contrast ratios

| Design | Text before | Text after | Placeholder before | Placeholder after |
| --- | ---: | ---: | ---: | ---: |
| Asfaltni plamen | 3.12 | 15.14 | 2.00 | 9.95 |
| Mjesečev ples | 2.91 | 15.22 | 1.91 | 9.99 |
| Sjene ulice | 2.94 | 15.12 | 1.92 | 9.93 |
| Čarobna ljubičasta | varies | 16.91 | varies | 11.04 |
| Neonski grad | varies | 15.98 | varies | 10.47 |
| Polarna svjetlost | 1.83 | 17.23 | 1.30 | 11.23 |
| Svemirski horizont | 3.79 | 16.16 | 1.90 | 10.57 |

The calculations use relative sRGB luminance and the computed text fill. Before the change the field added 48% white over the post surface. The old ratios use the recorded solid backings at 320 px with placeholder alpha applied over the resulting field. The two variable surfaces involve transparency or gradients, so their old ratios are omitted. The new field has an opaque background at all four widths.

The restricted Polarna svjetlost count and thumb changed from #d6f4ff on #4e7fbe (3.57) to #123047 on #f1fbff (12.98). The Neonski grad like button and thumb changed from #0d6efd over a gradient to #d6c4ff on #0b081d (12.37).

## Browser evidence and limits

Django rendered post 126 from an in-memory copy of the synthetic QA database. Each design used a separate rolled-back transaction. Test sessions logged out after rendering. The local GET previews covered a reader with an active like on the list and detail and a restricted reader on detail. The hidden browser compared 84 pairs at 320, 390, 768 and 1440 by 900 CSS px. All 1,260 sampled sizes and fonts matched. Three positions on the Svemirski desktop list moved up by 0.37 to 0.38 px. Document and sampled local horizontal overflow and action intersections were zero. Active states and comment destinations matched.

A separate QA preview prefilled the field and supplied autofocus. Across 28 post-change samples the field matched focus-visible, showed a solid outline and retained its text fill and placeholder opacity. The field was 86 px high with 16 px text through 768 and 12 px at 1440. At 390 the outline measured 2.67 px in #163b76 on all seven designs. Inspected the Mjesečev ples 390 px viewport with the focused field and submit button visible.

Automatic scrolling varied on fresh loads. On Svemirski horizont at 768 the field extended from y 866 to 952 in one 900 px high viewport. This preview adds autofocus for measurement. Check native keyboard scrolling separately before accepting position and tab order. Submission, custom palettes, other designs and desktop action sizes remain separate.

Django check and migration dry run passed. All 315 Django tests passed in 86.824 seconds and all 12 Node tests passed. Django warned about the absent staticfiles collection directory. Local evidence includes z/work/u05-night-comparison.json with transcribed samples and calculated ratios, plus the final-check, final-migrations, final-suite and node logs under the same prefix. QA servers stopped, hidden tabs closed and viewport reset.
