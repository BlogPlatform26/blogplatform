# U05 photo comment names, mentions and reactions

2027-01-01 on 977acc8. The [earlier field results](photo_comment_contrast.md) cover comment entry. This check covers published names and words on the ten photo designs outside the [previous seven](photo_saved_reader_palettes.md) and [night and stage group](stage_night_comment_names.md).

## What changed

The same purple through gold Premium gradient lost contrast on both light and dark cards. Premium names and SVG crowns now use the light treatment on Litica, Podvodna and Zlatni horizont and the dark treatment on the seven pale cards. Underlined mentions on the three dark designs inherit readable text. The first seven designs in the table have local opaque comment backgrounds. The last three keep the existing surfaces.

Litica and Podvodna could display the saved dark article ink on a dark comment card. They retain readable saved text and use #d5e5ff for weak or invalid colors locally. Their timestamps now have independent light ink across widths. Like and navigation labels use a dark backing with blue text, turning white during hover or keyboard focus. Stored settings, post content and the article palette are unchanged. These color and backing changes intentionally apply on desktop too.

| Design | Old name stop | New name bound | Old mention | New mention | Old word | New word |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Litica u noći | 1.395 | 13.574 | 1.203 | 13.755 | 1.336 | 13.755 |
| Podvodna tišina | 1.314 | 13.340 | 1.134 | 13.559 | 1.294 | 13.559 |
| Vodopad u magli | 1.174 | 6.154 | 4.950 | 5.504 | 6.927 | 7.703 |
| Planine u magli | 1.228 | 6.224 | 5.180 | 5.567 | 6.433 | 6.913 |
| Nebeski mir | 1.381 | 6.513 | 5.988 | 5.825 | 9.420 | 9.420 |
| Zlatni horizont | 1.395 | 13.120 | 1.203 | 12.185 | 5.206 | 12.185 |
| Iznad oblaka | 1.360 | 6.413 | 4.984 | 5.736 | 4.790 | 5.513 |
| Šumska svjetlost | 1.358 | 6.402 | 9.042 | 9.042 | 10.033 | 10.033 |
| Zlatno polje | 1.329 | 6.265 | 5.689 | 5.689 | 10.952 | 10.952 |
| Polje lavande | 1.198 | 5.649 | 9.576 | 9.576 | 9.576 | 9.576 |

Ratios are rounded CSS calculations using rendered text fill, opacity, icon pseudo-elements, SVG fill and stacked backgrounds. Previous translucent cards use the observed CSS layers and base colors. They do not bound every photographic crop. The old name column takes the weakest sampled gradient stop. For the new light text, component minima give a conservative bound. For dark text on pale cards, relative luminance along each opaque sRGB segment is convex, so the brightest endpoint bounds the segment. This matters for Polje lavande where combining channel maxima from unrelated stops would be too pessimistic.

## Browser checks

- 160 pairs at 320, 390, 768 and 1440 by 900 CSS px. Ten designs, factory and saved settings, unliked list and liked detail. The first two designs used #fffbe5 with #20252a, the others #182033 with #eef4ff. Each included an editable Premium reader comment with a mention and an 85-character token plus a regular author's response.
- Like and thumb on Litica and Podvodna improved from 4.666 and 4.506 at rest to 12.893. The Comments and Open links and icons also reached 12.893. At 1440 Shift+Tab from Comments reached Unlike and the pointer hovered the focused button. Label and thumb improved from 3.262 and 3.150 to 20.281. Zlatni horizont retained 19.803 on hover. No activation.
- Tab from Delete to Premium name and then mention reached 20 stops per version. Planine and Nebeski used 320, Litica, Podvodna and Vodopad 390, Šumska and Zlatno polje 768, Zlatni horizont, Iznad and Lavanda 1440. All final stops showed visible focus and hit the intended center. Before the change the first Nebeski reading caught scrolling. The repeat moved the focused name from viewport y 1480 to 614 and its center hit the username. Inspected Litica at 320 and Vodopad at 390 before and after.
- Across 2,240 paired elements font size, rounded width, height and horizontal position matched. No positive document or sampled local excess or control collisions. Tablet and desktop positions matched. Ten phone views on Planine, Nebeski and Zlatni horizont varied vertically by 15 to 16 px. At 390 on the same saved Nebeski detail, reloading reproduced header tops of 793.10 and 808.44 px with unchanged header height and left column height. This starts above the comment area. The cause remains open.

## Verification

36 targeted tests, 432 Django tests in 198.764 seconds and 44 Node tests passed. System check and migration dry run clean. Existing missing collected staticfiles directory warning. Django used a temporary in-memory copy of isolated QA data with logout and rollback. The GET snapshot server restarted after template changes, then stopped. Hidden tabs closed and viewport reset. Local z/work evidence uses the scenic-977acc8- prefix for before.json, after.json, comparison.json (transcribed browser aggregates), targeted, check, migrations, node and suite logs. Other roles, additional palettes and physical touch remain separate.
