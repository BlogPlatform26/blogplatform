# Premium comment names and crowns

2026-12-27, starting from 091a8fc. Extends the [four earlier samples](wide_touch_comments.md) to the rest of the eleven core themes and custom reader cards. The name used transparent text fill clipped to a purple, pink and gold gradient. Testing the link color alone missed the pale end on light backgrounds and the purple end on dark cards.

## Change

The comment template now chooses a gradient for the known factory settings in the eleven themes. On opaque custom Simple and Studio reader surfaces it chooses the dark or light gradient only when the full range is readable. Intermediate backgrounds use the already checked reader ink for both the name and the SVG crown. The light gradient's crown uses its final stop without a glow, including on Dark. The change intentionally applies to desktop as well as mobile. Other themes and unknown combinations retain their previous rules. No preference or post content is rewritten.

## Browser evidence

Nineteen synthetic signed-in reader cases, each with a liked post and a 103-character Premium comment author. Detail and list routes alternate across cases. Paired measurements at 320, 390, 768 and 1440 CSS pixels by 900. Sites were rendered using Django GETs on a memory copy of the QA data. Reader logout, transaction rollback, local GET-only snapshots and fresh template servers on each side.

| Theme or saved surface | Pairs | Weakest original gradient stop | Final name lower bound | Final crown minimum |
| --- | ---: | ---: | ---: | ---: |
| Default Right | 4 | 1.231 | 5.804 | 5.804 |
| Dark Right | 4 | 1.173 | 4.715 | 5.224 |
| Classic and Classic Right | 8 | 1.132 | 5.340 | 5.340 |
| Simple Image and Retro | 8 | 1.221 | 5.756 | 5.756 |
| Magazin | 4 | 1.379 | 6.504 | 6.504 |
| Default, Dark, Simple Pattern, Studio | 16 | 5.090 | 4.715 | 5.224 |
| Simple Pattern, Image, Retro and Studio on #14283b | 16 | 2.889 | 11.612 | 12.863 |
| Same four on #777777 | 16 | 1.163 | 4.690 | 4.690 |

The four earlier themes kept the same name gradient. The apparent difference in that row is the conservative calculation. The post-change lower bound uses the brightest endpoint for opaque dark sRGB gradients by convexity, channel minima #f1e2ac for light gradients and the computed text fill for solid names. The weakest actual light stop on Dark and Dark Right gave 5.090. Crown measurements use the child SVG fill. Backings come from the observed 8% foreground tint or 34% white over the solid surface, or the opaque card directly. These are CSS estimates. No gradient raster or physical device claim.

Across all 76 pairs, measured fonts and card-relative rectangles matched for name, crown, header, comment body, first word and Like. The first word fill and Like fill and backing matched. The crown gap was 5 px. No measured document or element excess or header/word intersection. From Comments, Tab via Open where present reached the Premium link with focus-visible in all 60 samples outside the earlier four controls. No form submissions. Inspected scrolled 390 px Dark Right and gray Studio viewports. Studio's post date looked faint on the custom gray background. Measure the actual date children and backing separately before changing that treatment.

## Verification

Fourteen targeted tests, 382 Django tests in 228.566 s and 25 Node tests passed. Django check and the migration dry run were clean. The test run reported the existing missing staticfiles directory warning. All 256 grayscale reader backgrounds were checked at the palette level.

The hidden tabs were closed, viewport reset and QA port 8017 verified free. Local z/work evidence includes premium-author-{before,after,comparison}.json with fixture metadata, compact browser transcriptions and calculated ratios, plus premium-author-{targeted,check,migrations,node,suite}.txt. Additional role, pointer, palette and design combinations remain open.
