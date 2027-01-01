# U05 post dates on Vodopad, Nebeski and Planine

2027-01-01 against d60aca9. The classic date year used 10 px text at 0.72 opacity. On desktop the photograph can show through the post. Each of these three themes now uses its own opaque date background and darker accent when the primary date color matches the factory value and the effect is solid. This includes the newspaper year, previously at 0.62 opacity. The change intentionally applies to desktop as well. A different solid color, a duo or a gradient keeps its own paint. This is a published post change. No calendar, editor or saved preference changes.

## Contrast

The first two ratios estimate the classic 390 px view below the photograph using the measured translucent white layers. They do not describe the old desktop photograph. The last two ratios use the actual child fill at full opacity on the new plain background or on an additional 10% accent tint where present.

| Design | Old day and month | Old year | New fill on background | Plain | Tinted |
| --- | ---: | ---: | --- | ---: | ---: |
| Vodopad u magli | 3.100 | 2.156 | #345541 on #f6f8f3 | 7.788 | 6.682 |
| Nebeski mir | 2.655 | 1.949 | #36567c on #f1f5fb | 6.907 | 5.963 |
| Planine u magli | 2.532 | 1.891 | #43566c on #f9fafc | 7.217 | 6.225 |

## Browser evidence

The hidden browser compared 312 guest list and detail pairs at 320, 390, 768 and 1440 by 900 CSS px. Ten styles at the default scale account for 240 pairs and 864 visible date parts including separators. Every measured part stayed within its background. The other 72 pairs used a custom solid color, duo or gradient in the classic style. Their sampled paint, fonts and geometry stayed identical.

At 320 px on Nebeski and Planine the 155.33 px header could not contain the padded date for 19 PROSINAC 2026. Reducing the inline gap to 3 px at widths through 360 px reduced minimal inline width from 165.97 to 149.97 px and ribbon and corner tag widths from 164.79 to 152.79 px. This spacing applies independently of the color effect. Only those 12 list and detail pairs changed geometry at a 0.01 px tolerance. No measured font changes, desktop movement, document overflow or text intersections above 1 px. The rotated Vodopad corner tag still reports 1 px local excess in its shell on both versions at all widths and in its header at 768. Its text fits and the document stays within the viewport.

Twelve additional classic detail pairs used Tab from the linked heading into the body link. The destination had a visible 2 px outline in all three themes at every width. Fixed-width navigation supersedes transient scroll readings during resizing. Inspected full viewport captures include the 320 px Nebeski corner tag and Planine classic date after scrolling and the 1440 px Vodopad date over the waterfall.

The first run was interrupted. The completed run used a restarted local GET server with separate template caches for the Git baseline and the working template, the same synthetic posts in memory, logout and rollback. Stopped the server, closed the hidden tab and reset the viewport. Local z/work evidence uses the dates-d60aca9- prefix with before.json and after.json fixture manifests, comparison.json for transcribed measurements and calculations, and run2- logs.

Passed 21 targeted tests, 441 Django tests in 367.599 seconds and 44 Node tests. System check and migration dry run clean. Existing missing collected staticfiles directory warning. Other date scales, custom effect contrast and remaining backgrounds and roles retain their own verification scope.
