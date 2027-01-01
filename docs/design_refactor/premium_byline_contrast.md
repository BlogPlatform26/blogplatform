# Premium signature contrast and keyboard focus

2027-01-01. U05 against 40b19bc, following [shared wrapping](shared_byline_wrapping.md). The scope is the signature below each post. Profiles, comments, article text and custom editor markup remain separate.

## Which surface is visible

Default, Classic and Dark and their Plus layouts have fixed signature backgrounds. Magazin also retains a pale signature when the article is dark. Studio uses the existing reader palette. Planine u magli normally uses a translucent white card. Saving a dark article background and pale body text used to leave the line pale on glass. The signature now respects that background locally and checks the chosen ink and link against it. With only a custom body ink, it uses pale paper and retains readable user ink. The factory glass card stays in place.

The new tag selects dark or light versions of the existing Premium gradient and a matching crown. If neither gradient fits Studio or custom Planine paper, both use the readable link color. A two-pixel current-color focus outline follows the author link. Color and focus changes are intentional on desktop too.

| Surface | Previous minimum | Final minimum | Final crown |
| --- | ---: | ---: | ---: |
| Default and Plus | 1.431 | 6.747 | 6.747 |
| Classic and Plus | 1.322 | 6.235 | 6.235 |
| Dark and Plus | 3.627 | 15.738 | 16.151 |
| Studio | 1.351 | 6.369 | 6.369 |
| Magazin | 1.379 | 6.504 | 8.015 |
| Planine below photo | 1.361 | 6.419 | 6.419 |
| Studio on #112233 | 3.102 | 13.459 | 13.812 |
| Studio on #777777 | 1.000 | 4.689 | 4.689 |
| Studio on #fffbe5 | 1.375 | 6.484 | 6.484 |

Values use the computed child fill, actual SVG path fill and CSS layers, with 1,001 sRGB samples per gradient segment. Magazin keeps its theme crown. In the saved Planine case, #fffbe5 on the flat part of the old card was 1.010. The new label reaches 15.519 on #112233 and the Premium name minimum is 13.459. Jedro retains its solid text fill despite the computed gradient. Simple Retro keeps its darker gradient.

At 1440 the Planine signature starts at y599.61 within the 1424.67 × 892.792 photo layer. The bundled 1536 × 1024 image covers the layer from center top. Mapping the long name and shorter control to source pixels, applying the vertical overlay then 42% white gives a minimum estimate of 1.360 for the old yellow endpoint and 6.414 for the new brown. The normal label estimate was 5.303. This model excludes the 9 px backdrop blur and glyph rasterization. At 768 the list signature starts at y873.45, below the 629.75 px layer. The phone signatures were below the 360 px layer.

## Comparison

The hidden browser used full 320, 390, 768 and 1440 by 900 CSS px viewports. Each width included 26 guest detail and ten list pairs with ordinary and Premium authors. The six main themes also used saved #112233 and #fffbe5. Studio had additional gray and pale surfaces. Long names included 23 consecutive M characters. Shift+Tab from Like reached the signature in ten cases each at 390 and 1440. Desktop hover kept focus in all ten. No actions submitted.

The 144 page pairs gave 1,224 paired element readings and 30 interaction pairs gave 270 more. No geometry, font size, wrapping or white-space changes. No document excess, local excess above 1 px, sampled row intersections above 1 px or name fragments escaping the row. The 112 changed Premium name readings include eight solid gray-surface fallbacks. The eight saved Planine comparisons show the new signature backing.

The same custom Planine fixture still has pale paragraph text on pale glass above the signature. Verify saved article text, links and headings including inline editor exceptions separately. The custom body-only fallback has a unit test, not a browser comparison here.

The GET server used an in-memory copy of isolated QA data with logout and rollback. Restarted after edits, stopped servers, closed hidden tabs and restored viewport settings. Local z/work evidence uses the ink-40b19bc- prefix with before.json, after.json, comparison.json (transcribed browser aggregates and calculated samples) and test logs.


Ten targeted tests, 437 Django tests in 226.031 seconds and 44 Node tests passed. System check and migration dry run clean. Existing collected staticfiles directory warning.
