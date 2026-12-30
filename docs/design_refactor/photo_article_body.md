# Long headings and links inside published articles

2026-12-31. U05 and U07. Baseline 787971f. A synthetic signed-in reader viewed a list and a detail page on each of eight photographic designs. The article included an h2, a paragraph link, a bold link in an h3, a 54-character unbroken h4, a quote and a 72-character link in a list. The local server served read-only snapshots from Django responses after logout and rollback of an in-memory QA database. It restarted between builds.

## Containment

The column clipped text even when the document width looked correct. The shared article rule now wraps long words in text-only posts as well as posts with media. Each viewport was 900 CSS px tall. Each row represents 16 paired pages.

| Width | Articles with local overflow before | Largest excess before in px | Links beyond article before | Overflow or escaped links after |
| --- | --- | --- | --- | --- |
| 320 | 16 | 525 | 16 | 0 |
| 390 | 16 | 455 | 16 | 0 |
| 768 | 16 | 437 | 4 | 0 |
| 1440 | 16 | 117 | 0 | 0 |

Neither build had document overflow or vertical intersections between consecutive article blocks. Font family, size, weight and line height matched across 640 pairs. The 64 article widths and main title measurements stayed fixed. All long h4s gained height. This is intentional on desktop too. At 1440 the list article grew by 28.32 px in each design.

## Reading surfaces

Child text fill and the nearest solid background gave the following ratios at 320 on the list. The headings include the bold child inside the h3 link. Across all widths and both routes the lowest heading, ordinary link and paragraph ratios were 4.802, 4.524 and 5.342. The quote stayed at 12.301.

| Theme | Heading | Ordinary link | Paragraph |
| --- | --- | --- | --- |
| Iznad oblaka | 8.190 | 7.224 | 8.190 |
| Šumska svjetlost | 6.341 | 4.524 | 9.042 |
| Zlatni horizont | 15.787 | 13.256 | 13.600 |
| Planine u magli | 4.802 | 7.217 | 5.342 |
| Polarna svjetlost | 12.980 | 7.703 | 12.980 |
| Vodopad u magli | 7.287 | 7.788 | 5.479 |
| Nebeski mir | 6.907 | 6.907 | 6.926 |
| Polje lavande | 10.361 | 9.576 | 9.576 |

Iznad oblaka had a factory heading ratio of 1.019 on pale paper. Only its article headings switch to the darker ink. Planine, Vodopad and Nebeski mir now have solid article backgrounds and darker links on factory settings. Previously the photograph behind the translucent card prevented a reliable lower bound. Nebeski mir also adjusts its default heading ink inside the article. The reading surface and color changes are intentional on desktop. Tests cover custom title retention and the background and body color guards for the three new surfaces.

## Interaction and checks

In the four changed palettes at each width, Tab moved from the paragraph link through the heading to the list link. Shift+Tab returned to the heading. All 16 list paths showed 2 px focus outlines, no document horizontal scroll and 2 px underlines on heading hover. Inspected scrolled 320 and 390 viewports. No link submitted a form. Physical devices, other palettes, editor insertion and other designs remain separate.

44 targeted Django tests and 421 full Django tests passed (184.736 seconds for the suite). 42 Node tests passed. System check and migration dry run were clean. The existing missing staticfiles directory warning remains. QA tabs closed, viewport reset and server stopped.

Local z/work/photo-article-body-{before,after,comparison}.json holds the scenarios and transcribed aggregates. The check, migrations, targeted, node and suite logs use the same prefix. A filename collision replaced earlier article-ink text logs. The earlier scenario JSON was regenerated from its original generator. The [older report](article_link_contrast.md) and its comparison JSON were unaffected.
