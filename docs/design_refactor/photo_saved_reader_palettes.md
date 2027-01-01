# U05 saved article colors and photo comment cards

2027-01-01 on 74a70d6. The signed-in reader had a Premium name and an editable comment containing an 85-character token. A second comment used an ordinary author. Lists showed Like (0) and detail pages showed Unlike (1). See [factory controls](photo_reader_action_states.md) and [custom headings](photo_custom_comment_labels.md) for complementary states.

Django saved the background and body color pairs in a temporary in-memory copy of the isolated QA database. Each response had the specified active pair. The three pairs were #fffcf0 with #182231, #102136 with #def1ff and #868686 with #bbbbbb. Each theme also had its factory pair. The QA client logged out and rolled back before the local server exposed GET snapshots with form submission disabled.

## What stayed readable

The hidden browser measured 56 views at each of 320, 390, 768 and 1440 by 900 CSS px. The 168 custom views matched the equivalent factory controls for measured text fill, backgrounds, opacity, font sizes and rounded rectangles. The heading can change separately. At 390 the Stara aleja detail heading used black on the saved gray and the default heading used light text on #251d18. The 390 Ružičasti vrt crop showed a dark heading panel above pale comment cards.

| Design | Comment card | Like backing | Timestamp at 1440 | Field | Hint | Unlike and thumb |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Ponoćna elegancija | #090f1c | #090f1c | 9.101 | 14.633 | 9.617 | 14.493 |
| Ružičasti vrt | #fff1f4 | #fff1f4 | 5.620 | 6.223 | 5.839 | 9.207 |
| Staza prema vrhovima | #2a2119 | #2a2119 | 8.415 | 12.522 | 10.705 | 12.134 |
| Mistična laguna | #2a123e | #2a123e | 9.349 | 14.334 | 12.476 | 13.136 |
| Jedro u suton | #fff7e9 | #132b3b | 7.737 | 18.229 | 18.229 | 11.573 |
| Stara aleja | #251d18 | #251d18 | 7.633 | 15.029 | 11.730 | 13.075 |
| Nebeska klasika | #f8f5ee | #f8f5ee | 7.875 | 7.875 | 6.472 | 6.789 |

Ratios use computed child fill, placeholder and icon pseudo-elements and opacity over the local backing. Minimum timestamp contrast was 6.050 on phones and 5.620 at 768 and 1440. Comment word contrast was at least 7.875 and submit text 5.169 rounded. Like, Unlike, Comments, Open and their sampled icons reached at least 6.788. The conservative per-channel bounds on Premium gradients gave 4.652 or better. Jedro used solid name fill. No document or sampled local horizontal excess or intersecting controls.

## Keyboard and desktop

On gray detail pages the reader tabbed from Comments to Edit, opened the editor, tabbed to Save and Cancel and pressed Enter on Cancel to return to Edit. Tab from the composer reached Submit and Shift+Tab returned to the field. Stara aleja used 320, Staza, Jedro and Nebeska 390, Ružičasti and Mistična 768 and Ponoćna 1440. All 49 stops had visible focus styling and passed center hit tests. Inspected the focused 320 Stara aleja composer.

Desktop Edit and Delete start at zero opacity. A first Edit sample caught the beginning of the transition. A separate settled 1440 check reached both controls on each design with Tab. All 14 centers and focus indicators passed, opacity reached one and the weakest icon contrast was 5.130 rounded. Inspected focused Edit in Ponoćna and Delete in Nebeska. No deletion or save. Fine-pointer desktop retained 34 px edit buttons, roughly 25 px Like height and 44 px Submit height. Like and Submit measured 48 px through tablet. The new comment field measured 86 px high throughout.

## Scope

No application or desktop changes. 31 targeted Django tests passed in 13.624 s and system check was clean. Local z/work evidence includes photo-74a70d6-before.json (routes and palettes), photo-74a70d6-comparison.json (transcribed browser aggregates), photo-74a70d6-targeted.txt and photo-74a70d6-check.txt. Tab closed, viewport reset and server stopped. This sample excludes physical touch, other roles, live editing and arbitrary palettes.
