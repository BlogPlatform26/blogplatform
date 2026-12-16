# U05 comments and likes on photographic designs

2026-12-17. Baseline 5f03a39. Six designs now supply opaque backgrounds for the new comment field in its normal and focused states. Other themes retain the existing fallback. The shared field previously layered 48% white over the photograph and 62% on focus. The photo varies, so the table reports the resulting contrast after the change. Ratios use the computed text fill, including the placeholder and thumb pseudo-elements, and sRGB luminance. Stara aleja also needed a lighter placeholder.

| Design | New comment | Placeholder | Active like and thumb | Restricted count and thumb |
| --- | ---: | ---: | ---: | ---: |
| Mistično jezero | 14.334 | 12.476 | 13.136 | 13.136 |
| Ponoćna elegancija | 14.633 | 9.617 | 14.493 | 14.493 |
| Stara aleja | 15.029 | 11.730 | 13.075 | 11.919 |
| Staza prema vrhovima | 12.522 | 10.705 | 12.134 | 12.134 |
| Večer uz jezero | 13.057 | 10.540 | 11.749 | 11.749 |
| Večer zaljubljenih | 14.432 | 9.592 | 11.716 | 11.716 |
| Jedro u suton | 18.229 | 18.229 | 11.573 | 11.573 |

On Staza prema vrhovima the card's pale text fill also reached controls with white backgrounds. Removing that inherited fill from the container raised contrast on editing from 1.217 to 15.426, Cancel from 1.217 to 10.307 and Save from 3.698 to 4.501. The pencil and trash glyphs changed from #f5e7d3 to #242424 on white through tablet. On Jedro u suton the actual new comment fill was already dark on cream. White labels on the primary buttons raised Submit from 3.643 to 5.169 and Save from 4.183 to 4.501.

Both evening designs now have solid backgrounds behind comments and post actions. A 390 px inspection exposed a blue author link over the photograph. A further 24 pairs verified the author line, ordinary author link, actions and comments heading on both themes. Font sizes and rectangles matched, with an 8 px gap between author and actions. Link contrast is 11.749 and 11.716 respectively. The ordinary author rule excludes premium links.

## Verification

Django rendered post 126 in separate rolled-back transactions on an in-memory copy of the QA snapshot. Sessions logged out after rendering. The hidden browser used GET previews at 320, 390, 768 and 1440 by 900. On each design a reader with an active like saw list and detail buttons. A restricted reader saw a static count and no new comment field on detail. All 84 pairs retained action states. All 672 samples matched for document position, size and font size. No document or sampled local horizontal excess or measured control collisions. Color and backing changes intentionally apply on desktop too.

In 28 extra pairs a prefilled field received autofocus. Each final sample had a solid focus outline. Enter opened the reader's inline editor on each design. At 390 on Staza and Večer zaljubljenih, Tab moved to Save and Cancel, then Enter closed the form and returned visible focus to Edit. Inspected both scrolled viewports before and after the relevant corrections. No new saves, deletions or like submissions. Pointer states, custom content, premium gradients and desktop target sizes remain separate.

System check and migration dry run passed, along with 316 Django tests in 73.897 seconds and 12 Node tests. The existing staticfiles directory warning remains. Servers stopped, tabs closed and viewport reset. Local evidence includes z/work/u05-dusk-comparison.json with transcribed samples and the corresponding Node, check, migration and suite logs.

## Twelve catalog designs

2026-12-17. Compared with 2563973. All twelve keys below belong to Profile.TEMPLATE_CHOICES. Two previously sampled templates, vecer_uz_jezero and vecer_zaljubljenih, are outside that list of 37. The catalog label for misticno_jezero is Mistična laguna.

| Template | Placeholder | Focused text | Restricted like and thumb |
| --- | ---: | ---: | ---: |
| litica_noci | 1.990 → 11.191 | 2.676 → 17.014 | 1.224 → 12.524 |
| podvodna_tisina | 1.944 → 11.191 | 2.606 → 17.014 | 1.201 → 12.096 |
| vodopad_u_magli | 2.500 → 7.028 | 8.149 → 8.149 | 7.684 → 7.684 |
| planine_u_magli | 2.140 → 4.875 | 5.475 → 5.475 | 7.171 → 7.171 |
| nebeski_mir | 2.758 → 8.878 | 10.309 → 10.309 | 6.585 → 6.585 |
| zlatni_horizont | 1.802 → 10.014 | 2.393 → 15.073 | 15.365 → 15.365 |
| iznad_oblaka | 2.016 → 6.086 | 6.984 → 6.984 | 4.021 → 8.190 |
| sumska_svjetlost | 1.946 → 5.076 | 5.907 → 5.907 | 3.538 → 9.042 |
| zlatno_polje | 2.231 → 10.511 | 12.247 → 12.247 | 11.808 → 11.808 |
| polje_lavande | 2.446 → 9.200 | 10.782 → 10.782 | 9.576 → 9.576 |
| nebeska_klasika | photo → 6.471 | photo → 7.875 | 6.789 → 6.789 |
| ruzicasti_vrt | photo → 5.839 | photo → 6.223 | 9.207 → 9.207 |

Ratios use the computed text fill, alpha and sRGB backing at 320. Photo indicates that the old layers depended on image pixels. Three dark fields now have opaque backgrounds in both states. Seven lighter fields retain their backgrounds and use 95% of the text color for the hint. Nebeska klasika and Ružičasti vrt use light solid fields and restricted notices. The Ružičasti vrt Save label rose from 2.590 to 4.501 after isolating the card text fill from the controls. Color changes intentionally include desktop.

At 768 the submit button squeezed the field on Zlatni horizont from the available 249.04 px to 116.14 px and on Iznad oblaka from 250.38 to 117.47. Between 768 and 991.98 the button now sits below a full-width field. Its bottom moves down 60 px. The 767, 768, 991 and 992 probes had no document or field excess or control collisions. At 768 on Iznad, typing and Tab reached the visibly focused submit button.

The hidden browser compared 192 pairs at 320, 390, 768 and 1440 by 900. States were reader list and detail with a like, detail without a like and restricted detail. The restricted count remained static and the form absent. All 1,536 samples retained font size. The only rectangle changes were the two tablet fields, their placeholders and submit buttons across three states each. Document and sampled local overflow and action collisions were zero. Additional pairs covered 48 prefilled focused fields with outlines and 48 restriction messages. Inspected Litica at 320, Iznad at 768 and Ružičasti vrt editing at 390. On the latter, Tab reached Save then Cancel and Enter restored Edit focus.

The previews used post 126 with synthetic sessions and rolled-back in-memory transactions. No browser writes to posts or reactions. Custom colors, pointer interactions, native device keyboards and desktop target sizes remain separate. Sessions logged out, temporary tabs closed, viewport reset and servers stopped. System check and migration dry run passed, as did 316 Django tests in 86.637 seconds and 12 Node tests. The existing staticfiles warning remains. Local z/work/u05-photo-reader-comparison.json contains transcribed samples. Check, migrations, suite and Node logs use the same prefix.
