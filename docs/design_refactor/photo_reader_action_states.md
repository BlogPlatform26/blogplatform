# U05 reactions on seven photographic designs

2026-12-29 at fdd5415. A signed-in synthetic reader saw Like (0), Comments (1) and Open post on the blog list. The detail page showed Unlike (1) and Comments (1) after a like was added to the temporary fixture. Django rendered these GET snapshots from an in-memory backup of the isolated QA database, then logged out and rolled back the fixture. The hidden browser could not submit forms.

## Rendered states

Each design contributed 20 controls at rest and 20 keyboard focus stops across 320, 390, 768 and 1440 by 900 CSS px. Shift+Tab from Comments reached Like or Unlike, then Tab returned to Comments and continued to Open post on the list. At 1440 the pointer moved over each of the five controls across both routes. Readings used the rendered text and icon pseudo-element fill over the local opaque CSS background, including the link background under the pointer.

| Design | Minimum resting text and icon | Minimum focused text and icon | Minimum hover text | Minimum hover icon |
| --- | ---: | ---: | ---: | ---: |
| Ponoćna elegancija | 14.493 | 14.493 | 14.493 | 12.876 |
| Ružičasti vrt | 9.207 | 9.207 | 9.207 | 9.207 |
| Staza prema vrhovima | 12.134 | 12.134 | 12.134 | 12.134 |
| Mistično jezero | 13.136 | 13.136 | 13.136 | 11.346 |
| Jedro u suton | 11.573 | 11.573 | 11.573 | 11.573 |
| Stara aleja | 13.075 | 13.075 | 13.075 | 13.075 |
| Nebeska klasika | 6.789 | 6.789 | 6.789 | 6.789 |

All 35 pointer targets matched hover and center hit tests. On 18 links the icon kept its original fill when the text changed. None of the 140 keyboard stops missed focus-visible, a solid outline or a center hit. The 320 Mistično jezero scrolled viewport showed the focused Like button with a 5 px white halo and a 2.667 px #163b76 outline. Across the 56 layouts controls were 48 px high through tablet and 25 to 28.313 px high on the fine-pointer desktop. Font sizes were 14 to 16 px. No positive document, action row or sampled control horizontal excess or overlapping targets.

No application changes. This checks rendering and reachability, without activation, real touch hardware, guest or restricted roles or arbitrary saved palettes. The local route list and transcribed measurements are in z/work/photo-actions-routes.json and photo-actions-comparison.json. Viewport reset, tab closed and server stopped.
