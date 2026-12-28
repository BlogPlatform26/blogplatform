# Readable links within published posts

Against 78d4425, photo designs Iznad oblaka and Polarna svjetlost now distinguish the article's solid reading surface from navigation. Simple Pattern, Image and Retro use the existing reader palette for custom settings and an opaque accent for factory links. The three Simple designs underline links even when the only readable choice is the body color. The stylesheet scopes the change to article content. A 2 px outline identifies keyboard focus and the underline thickens on hover.

This intentionally changes link colors and focus on desktop as well as mobile. For Simple palettes with insufficient body contrast the inherited text color changes too. Readable user colors, stored settings and explicit editor text styles are preserved. Šumska svjetlost remains a passing comparison.

## Browser comparison

The signed-in synthetic reader saw each list and detail at 320, 390, 768 and 1440 by 900 CSS px. Compared computed child text fill and actual opaque backing for a normal link and bold link. The editor span kept #ffdc00 on #202020 in every pair. No measured changes in link and paragraph rectangles, first font family, size, weight or backing across 120 pairs. No document or sampled local excess or overlap between adjacent link fragments. Link ink changed in 112 pairs and inherited paragraph ink in 48.

| Surface | Before | After |
| --- | ---: | ---: |
| Iznad oblaka | 4.175 | 7.224 |
| Polarna svjetlost | 1.043 | 7.703 |
| Šumska svjetlost | 4.524 | 4.524 |
| Simple Pattern and Image | 3.568 | 5.582 |
| Simple Retro | 3.445 | 6.029 |
| All three on #14283b | 4.179 | 13.571 |
| All three on #777777 | 1.244 | 4.689 |
| Pattern and Image on #fafafa | 3.448 | 5.394 |
| Retro on #fafafa | 3.448 | 6.033 |

Custom configurations requested #ecf4ff body ink. Its contrast on the gray and pale surfaces increased from 4.041 and 1.062 to 4.689 and 20.119 respectively. Dark settings retained the original light ink. The regression test renders all changed palettes, checks link and custom body contrast and verifies retention of manually colored text. This does not certify arbitrary colors entered by an author.

Shift+Tab from the bold link reached the first link with visible focus and a center hit on 32 detail samples per build. Covered the five changed factory themes and three custom Pattern backgrounds at four widths. Eight desktop hover samples on focused links kept the measured ink with a 2 px underline. Inspected the scrolled 320 Polarna viewport and confirmed Enter targeted comments-detail. No reactions submitted.

The Django client logged out and rolled back before serving read-only snapshots, with a server restart after the template change. Hidden tabs closed, viewport reset and port 8017 verified free. Local z/work/article-ink-before.json and article-ink-after.json record the scenarios. article-ink-comparison.json holds transcribed measurement aggregates. 19 targeted tests, 397 Django tests in 120.966 s, 31 Node tests, system check and migration dry run passed. Existing warning about missing collected static files.

## Separate check of the factory Default gradient

Reused the [date measurements](default_date_contrast.md) for all 48 visible day and month elements across eight blog and detail views. Opacity was one, fill transparent and the computed gradient ran from #7a2cff to #755600 over white. For opaque sRGB interpolation each channel lies between its endpoint values. Taking the maximum of each channel gives #7a56ff and a conservative contrast bound of 4.562 to 1. Splitting the interpolation into 16 equal intervals, rounding each channel maximum up and taking the lowest contrast gives at least 5.709 to 1. Relative luminance is increasing in each channel. See z/work/factory-default/date-interval-bound.json. This covers the calculated color range for that interpolation model only. Raster samples, antialiasing and other interpolation spaces remain separate. No date CSS changed.
