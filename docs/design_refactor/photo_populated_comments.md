# Populated photo comment cards

2026-12-29 against 70706d7. The old Premium name used transparent fill over a purple to gold gradient. The first stop was faint on dark cards and the last on pale cards. In the two evening templates the purple mention was also hard to read.

## Changes and bounds

Six designs reuse the existing light or dark Premium treatment when body text and content backing match factory settings. The two evening templates have fixed dark cards and now use the light treatment and their existing accent for mentions. These two templates were rendered directly on synthetic accounts and are outside the current customization list. Jedro u suton already paints a solid blue name over its gradient. It remains unchanged.

| Design | Card | Old weakest stop or solid | New name lower bound | New SVG crown |
| --- | --- | ---: | ---: | ---: |
| Ponoćna elegancija | #090f1c | 3.678 | 14.785 | 16.377 |
| Ružičasti vrt | #fff1f4 | 1.304 | 6.149 | 6.149 |
| Staza prema vrhovima | #2a2119 | 3.033 | 12.191 | 13.505 |
| Mistična laguna | #2a123e | 3.215 | 12.925 | 14.317 |
| Jedro u suton | #fff7e9 | 7.586 | 7.586 | 7.586 |
| Stara aleja | #251d18 | 3.182 | 12.791 | 14.170 |
| Nebeska klasika | #f8f5ee | 1.314 | 6.197 | 6.197 |
| Večer uz jezero | #381a17 | 3.037 | 12.207 | 13.522 |
| Večer zaljubljenih | #240a08 | 3.595 | 14.452 | 16.009 |

Computed from browser child text fill, background clipping and gradient stops, opaque card and SVG path fill. For sRGB interpolation the light gradient uses channel minima #f1e2ac as a conservative bound. The dark gradient uses its brightest stop #835000 because relative luminance is convex on each sRGB segment. These calculations do not sample raster pixels. Underlined mentions improved from 2.620 to 11.749 on Večer uz jezero and from 3.102 to 11.716 on Večer zaljubljenih. Both links retained their new fill on keyboard focus.

## Comparison

A signed-in reader saw their own 78-character name, a 103-character mention and a 108-character word, a Premium reply with a 102-character name and a second mention, and an anonymous comment. List and detail at 320, 390, 768 and 1440 by 900 yielded 72 ordinary pairs and 48 additional pairs with #345678 body text in six configurable designs. Local GET snapshots came from Django on an in-memory backup of the synthetic QA database. Logged out and rolled back before serving. Restarted after editing templates. The final paired server loaded original components and tags from Git in memory.

- First measurements during resizing caught up to 1.5 px of movement during the edit and delete transition. Compared again at fixed widths, reading through the transition to the opaque mobile action background. All 120 pairs matched on sampled rectangles, font sizes and text decoration, including desktop. No document or sampled local excess, name and action collisions or other sampled overlaps. Custom and Jedro controls matched. The deliberate desktop changes affect Premium colors and crown styling and the evening mentions.
- On detail pages, Tab reached the first mention, Premium link and second mention with visible focus and a hit at the text center on all 108 stops per build after scrolling settled. The shared mention scroll margin adds 8 px of clearance. At 320 the final link bottom moved from 899.68–900.32 to 891.68–892.32 in all nine designs. The separate Jedro Premium link still ends at 899.98 on 390. Inspected 390 crops of the lake evening and Nebeska cards, a 320 scrolled Ponoćna viewport and a 1440 Ružičasti vrt crop.
- Passed 47 targeted and 404 full Django tests (159.253 s full), 31 Node tests, system and migration checks. Local z/work evidence includes photo-full-expanded-before.json, photo-full-after.json, photo-full-paired.json, photo-full-comparison.json (transcribed aggregates) and photo-full-{targeted,check,migrations,node,suite}.txt. Restored viewport and closed the tab and server.

No live submissions, physical device or arbitrary palette claims. Continue remaining reader pointer and custom cases and the separate account, physical touch and gradient checks.
