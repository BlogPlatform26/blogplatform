# Planine u magli articles with saved colors

2027-01-01. U05. The [signature fix](premium_byline_contrast.md) exposed a separate issue on the same page. A saved background of #112233 and text of #fffbe5 left the body on a translucent white card. At 390 px the first paragraph and list were barely visible. A pale custom title also vanished over the mountain at 1440 px.

## What changes

The article, main title and signature share the same saved paper and readable ink selection. The paper extends 6 CSS px past the article to cover the link focus ring without changing layout. Inner headings and the main title use the saved title ink when readable. A body-only choice uses the signature's pale paper. The fallback changes computed colors locally without editing preferences. This is intentional on desktop too. The factory design and title-only settings keep the existing rules.

## Browser results

| Saved settings | Paragraph before | Paragraph after | Heading after | Ordinary link after |
| --- | ---: | ---: | ---: | ---: |
| #112233 and #fffbe5 | 1.010 | 15.519 | 15.519 | 15.519 |
| #112233 alone | 5.308 | 16.148 | 16.148 | 16.148 |
| #fffbe5 ink only | 1.010 | 5.302 | 4.766 | 7.163 |
| #334455 ink only | 9.520 | 9.509 | 4.766 | 7.163 |
| #777777 and #fffbe5 | 1.010 | 4.689 | 4.689 | 4.689 |
| #fffbe5 and #112233 with #123abc title | 15.364 | 15.519 | 8.562 | 7.243 |
| #112233 and #bbbbbb with #fafabc title | 1.827 | 8.411 | 14.968 | 8.411 |

Before values estimate 42% white over #f6f5f2 below the photograph. They exclude blur and do not estimate the title over the actual photo. After values use opaque computed surfaces and child text fill. The linked h4 matched the heading and the strong child matched the ordinary link. Editor yellow on #202020 and the pale quote with purple source were unchanged.

- The hidden browser compared list and detail pages at 320, 390, 768 and 1440 by 900 CSS px. Each width had seven saved combinations and four controls (factory, title only, Vodopad and Nebeski). All 88 page pairs and 18 interaction pairs used 17 element readings each. Controls, signatures, editor spans, quotes and source links retained their fills and backing.
- Tab from the linked heading reached the body link at 390 and 1440 in six cases per width. The 2 px outline stayed in view. Desktop pointer hover retained focus in those six cases. No links submitted. Inspected full viewport images included the scrolled phone and the desktop with the custom pale title.
- No document or local horizontal excess, or intersections between consecutive article children. No width, height, x, font family, size, weight or line height changes. The maximum absolute y difference was below 0.000062 px in 37 of 1,802 readings.

The 1440 px sidebar profile still inherits faint text over the photograph. Check the blog name, counts, author link, Premium gradient and crown separately. The title-only comparison used readable blue. Other custom title-only colors and unrelated optional content remain open.

The local GET server used an in-memory copy of isolated QA data with logout and rollback before serving, then a restart for the new build. Both servers and hidden tabs closed and viewport overrides reset. Local z/work evidence uses the planine-11cf743- prefix with before.json and after.json fixture manifests, comparison.json (transcribed browser aggregates and calculated ratios) and test logs.

Passed 19 targeted tests, 438 Django tests in 238.580 seconds and 44 Node tests. System check and migration dry run clean. Existing missing collected staticfiles directory warning.
