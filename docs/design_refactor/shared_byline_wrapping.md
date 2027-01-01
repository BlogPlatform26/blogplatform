# Shared signature wrapping

2027-01-01. U05 against cb6f5d8. The [polar and space repair](polar_space_profile_byline.md) exposed a failure mode that a document width check misses. Other designs include the same end-aligned row from post_actions.html, sometimes with a different post container.

## Reproduction and change

A synthetic guest viewed lists and details with 30 consecutive username characters, including 23 capital M characters. Ordinary and Premium names were measured separately. The shared flex child had an automatic minimum width. Its right edge stayed aligned while its left edge escaped the post. Both the document and local scroll excess checks missed the defect.

Move the rule previously repeated for Simple and two photo themes to the common CSS in base.html. Give the signature, Premium wrapper and username a zero minimum width, a 100% maximum and overflow-wrap anywhere. The existing Django list contract now checks markup and the common rule for every registered design. A detail response checks the same contract. This is separate from the six browser examples.

| Detail | 320 ordinary x | 320 Premium x | Final 320 x | 390 ordinary x | 390 Premium x | Final 390 x |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Default | −48.60 | −68.38 | 36 | 21.40 | 1.63 | 36 |
| Studio (soho) | −73.27 | −93.04 | 60.67 | −3.27 | −23.04 | 60.67 |
| Magazin | −68.60 | −88.38 | 34.67 | 1.40 | −18.38 | 34.67 |
| Planine u magli | −87.27 | −106.27 | 74.67 | −17.27 | −36.27 | 74.67 |

Positive positions before the change could still be outside the column. Simple Retro and Jedro u suton already wrapped. Short names on Default, Jedro and Planine were controls.

## Browser results

The hidden browser used full viewports of 320, 390, 768 and 1440 by 900 CSS px. In 120 page pairs, 16 list or detail signatures at each phone width escaped the row before the change. All fit after it. In 22 of those 32 pages the row grew by up to 24.33 px and pushed the actions down. The other 88 page pairs had unchanged measured geometry, including all tablet and desktop pages. Across 864 paired element readings, no changes to font size, actual fill, SVG fill, opacity, background layers or white-space. No document excess, sampled local excess above 1 px or row intersections with the article or actions above 1 px.

On details, Shift+Tab from Like reached the author with visible focus in all 16 phone cases each time. The ordinary link fragments or Premium username were fully inside the row and vertically visible in zero cases before and all 16 after. No actions submitted.

## Separate contrast finding

The original Premium gradient remains active on Default, Studio, Magazin and Planine. Against the measured light surfaces, the yellow endpoint #ffd34d gives 1.431, 1.351 and 1.379 respectively for the first three. For Planine the flat base estimate is 1.361 under a 42% white layer. Test photo exposure separately. The crown was gold except on Magazin. Simple Retro used the darker gradient and Jedro painted solid light text despite its computed background image. Compare saved palettes before changing the affected gradient and crown.

Temporary GET snapshots used a read-only copy of synthetic QA data in memory with logout and rollback. Restarted after the template change, stopped servers, closed hidden tabs and restored viewport settings. Local z/work evidence uses the byline-cb6f5d8- prefix with before.json, after.json, comparison.json (transcribed browser aggregates and contrast calculations) and test logs.

Nine targeted tests, 436 Django tests in 209.919 seconds and 44 Node tests passed. System check and migration dry run clean. Existing missing collected staticfiles directory warning. Other column widths, user content and per-design color combinations remain separate.
