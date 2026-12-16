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
