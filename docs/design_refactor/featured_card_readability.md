# U01 featured cards, dates and paging

2026-12-16. Paired guest template checks against 7045293 in a hidden browser at 320, 390, 768 and 1440 CSS px, each 900 px high. The local GET harness supplied QA posts 221 through 228, changing names, titles and premium status in memory. Cases included short names, an unbroken name, two names differing only in their final letter, all posts and populated search. The harness did not change database fixtures or production routes.

## Results

| CSS width | 320 | 390 | 768 | 1440 |
| --- | ---: | ---: | ---: | ---: |
| First primary card width, unchanged | 193.417 | 263.417 | 520.833 | 536.750 |
| Primary title size, unchanged | 21.36 | 21.57 | 22.704 | 24 |
| First primary card added height | 13 | 13 | 14.25 | 14.25 |
| Secondary columns, unchanged | 1 | 1 | 3 | 6 |
| Clipped name height before, similar names | 34 | 17 | 50 | 50 |
| Clipped name height before, unbroken name | 50 | 34 | 84 | 84 |
| Clipped name height after, both cases | 0 | 0 | 0 | 0 |
| Short secondary card height, unchanged | 374.063 | 444.063 | 324.281 | 311.844 |
| Pagination height before | 44 | 44 | 30.333 | 30.333 |
| Pagination height after | 48 | 48 | 48 | 48 |

The time used to intersect the cover on phones and the heading box on larger screens on all six primary cards. A separate right-aligned row leaves 6 px clear on each, including the premium example. Fixed-width reload pairs excluded the heading transition during resizing. First title dimensions matched in featured and all posts. The time keeps its 12/13 px weight 600 font. Its new #514951 fill gives 8.67 to 1 on white. The premium card retains layered radial gradients over a translucent cream gradient, so that ratio only applies to the solid backing.

Secondary names now wrap in full at 13 px on white. The desktop crop showed both A and B endings. Phone confirmation used DOM dimensions because a deep screenshot crop missed the row. The 16 px bold title keeps its two-line preview. Local horizontal excess for the unbroken 1440 title fell from 1152 px to zero. No document overflow or secondary card overlap appeared. The two links still point to posts 227 and 228.

Day and month use transparent text fill over a clipped gradient on a white date box. At 26 px bold and 12 px regular the new purple and ochre stops give 8.14 and 6.80 to 1 against white. The former yellow stop gave 1.45. Search and all-post next links kept their destinations, including the populated search query and scope. No post, follow or account actions were submitted.

Desktop changes are intentional. Time has its own row, long names and some title previews take more vertical space, dates are darker and paging targets are taller. Short secondary card dimensions and the existing title gradient are preserved.

## Evidence and limits

Local z/work/u01-discovery-comparison.json contains selected measurements and historical phase103h JPEG samples. The latter cover 16, 10, 16 and 9 visible title lines respectively. Each line contains a dark sample with contrast above 9 to 1 against nearby white. These peak values cannot establish the weakest glyph contrast. The tablet sample excludes the first line and text below the viewport. Native hover, premium backing extremes, role-specific interaction and other journey checks remain open.

Django check and migration dry run passed. All 311 Django tests passed in 92.913 seconds and all 12 Node tests passed. Django warned about the absent staticfiles collection directory. Local logs use the z/work/u01-discovery- prefix. The QA server stopped, the temporary tabs closed and the viewport override was reset.
