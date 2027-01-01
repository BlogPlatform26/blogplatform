# Profile and byline on Polarna svjetlost and Svemirski horizont

2027-01-01. U05. The comparison starts at f3ebc5b. See [previous role and post date checks](night_role_actions_and_dates.md).

## Clipped name on phones

The signature is the end-aligned child of a flex row. Its automatic minimum width let the Premium name push the start of the row off the screen. The document still reported zero horizontal excess. The two themes now allow the signature, Premium wrapper and username to shrink and break inside an unspaced name.

| Viewport width | Original left edge, polar / space | Final left edge | Final width | Original / final height |
| --- | --- | --- | --- | --- |
| 320 | −102.50 / −101.73 | 71.67 | 161.33 | 63 / 87.33 |
| 390 | −32.50 / −31.73 | 71.67 | 231.33 | 63 / 73.33 |

The extra height moves the actions and later content down only for the wrapped signatures. Eight list or detail views formerly escaped the article. All now fit. Shift+Tab on the detail page reached the signature from the first action link for the restricted reader. Each of the three name lines at 320 and two at 390 hit the same anchor in both themes. The visible focus ring surrounded the wrapped name.

## Reading surfaces

At 768 the polar signature and profile were below the photo. The pale text over #4e7fbe gave 3.553 and the blog name at 0.8 opacity gave 2.862. The space signature crossed the city at y374.28. Its sampled ordinary link ink reached at least 6.794 for this fixture. At 1440 both profiles crossed bright pixels. Mapping the short profile rectangle to each bundled image and applying its gradient yielded minima of 1.334 on ice and 1.928 over the planet. These samples indicate exposure within the rectangle, not glyph-level measurements.

Both designs use an opaque navy surface behind the identity, restriction notice and menu trigger. The space byline uses the same surface to support the light Premium gradient. The polar byline extends the existing pale link background. These fixed labels retained the theme ink even with saved article colors #20252a and #fffbe5. The article itself and the date customization rules were left alone.

| Measured ink against the final background | Polarna | Svemirski |
| --- | ---: | ---: |
| Name and counts | 14.210 | 12.901 |
| Blog name, opacity 0.8 | 9.487 | 8.672 |
| Upoznaj autora, opacity 0.92 | 12.177 | 11.082 |
| Signature | 12.980 | 12.901 |
| Author link at rest | 12.980 | 11.190 |
| Author link with focus and hover | 16.195 | 11.190 |
| Premium signature gradient minimum, sampled in sRGB | 6.420 | 13.717 |

The profile Premium gradient minimum was 13.717. Actual SVG fills were #ffedac on navy and #835000 on pale. The new surfaces, Premium gradient colors, focus outlines and crown alignment are intentional on desktop too. Removing the upward transform moved the crown down 6.05 px in the profile and 4.90 px in the signature. Desktop text geometry did not move. The existing focus treatment of the three-dot trigger was retained.

## Verification

A hidden browser used full 320, 390, 768 and 1440 by 900 CSS px viewports. Each design had a guest, a restricted reader with a long Premium author and 64 unbroken blog title characters, a guest with saved colors and a signed-in reader. Lists and details gave 64 page pairs. Another 34 keyboard and six pointer comparisons covered profile links across widths and ordinary desktop signature links. Across 1,376 paired element records there were no font size changes, document overflow, sampled scroll excess or sibling intersections above 1 px. The separate article-boundary check caught the eight failures above. No follow, reaction or restriction writes.

GET snapshots came from an in-memory copy of isolated QA data. Sessions logged out and data rolled back before serving. The server restarted for the new template and stopped after comparison. Hidden tabs closed and viewport overrides reset. Local z/work evidence uses the profile-f3ebc5b- prefix with bioBefore.json, bioTrial.json, comparison.json (transcribed browser aggregates and calculated samples) and the test logs.

Nine targeted tests, 436 Django tests in 192.038 seconds and 44 Node tests passed. System check and migration dry run clean. The existing collected staticfiles directory warning remains. The new rendering test covers the two themes and a Default control. This comparison does not establish other designs, all saved palettes, very long ordinary account names or physical device behavior.
