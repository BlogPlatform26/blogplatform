# Wide editor content on published blogs

Compared with 8e6466c. An oversized image and table from the editor could widen a page or escape a column even when the document itself had no horizontal scroll. In the 768 px single-column layouts of Ponoćna elegancija and Stara aleja the grid itself grew beyond its container.

## Changes

The shared blog layout limits the intrinsic width of rich content with images, preformatted text or tables. Images fit the column and long code lines wrap for display. Native tables keep their columns and markup inside independent horizontal scroll containers. ResizeObserver makes overflowing regions keyboard-reachable with a Croatian accessible name. Fitting tables do not need an extra Tab stop. The live analytics widget is excluded. No changes to stored HTML, the editor, allowed tags or the video player.

This intentionally affects oversized content on desktop too. An image or table wider than the reading column no longer extends into the next column. The desktop column widths, measured small tables and text styling remained unchanged.

## Before and after

A signed-in reader opened the blog and post detail of Default, Simple Pattern, Studio, Magazin, Ponoćna elegancija and Stara aleja. Each page had an article and a user box. Both contained sanitized HTML with a local 2048 × 1365 photo declared at 1200 × 800, a long unbroken code sample, an eight-column 1080 px table with a spanning cell and links at both ends, and a small two-cell table. Each row represents 12 page pairs and 24 content pairs at height 900.

| Width | Pages wider than viewport before | Max excess px | Content blocks with local excess before | Blocks beyond viewport before | Pages or blocks with excess after |
|---|---:|---:|---:|---:|---:|
| 320 | 8 | 932 | 24 | 0 | 0 |
| 390 | 8 | 928 | 24 | 0 | 0 |
| 768 | 8 | 816 | 16 | 8 | 0 |
| 1440 | 4 | 718 | 24 | 0 | 0 |

All 96 large tables retained their authored width with intentional local scrolling. All 96 small tables matched their original dimensions. No sampled adjacent content overlap or code overflow above one pixel remained. Only the eight out-of-bounds blocks changed width. The Ponoćna post and box went from 1200 and 1220 to 634.67 and 654.67 px. Stara aleja went from 1200 to 650.67 px for both. Code, first table link and small cell font sizes, actual text fill, backing layers and opacity matched their paired samples. No claim of independent palette acceptance.

Across six representative pages at the four widths, Shift+Tab from the first link reached the focus-visible scroll region. Tab returned to the first link then reached the last. All twelve last links passed center hit testing with document scrollX zero. Only the wide tables had focusable named regions after layout. The twelve sampled photo content ratios after removing borders and padding were 1.50037 to 1.50045 against 1.50037 intrinsic. Inspected the scrolled Default 320 px viewport. These checks cover current browser behavior with JavaScript and ResizeObserver. Physical touch, alternate editors and arbitrary nested formatting remain separate.

The server served read-only snapshots from a rolled-back in-memory QA database after signing the client out. Restarted before verifying changes. Closed the hidden tab, reset viewport and verified port 8017 free. Local z/work/embed-before.json and embed-after.json preserve fixture HTML and routes. embed-comparison.json contains transcribed measurement aggregates and focus samples. Test logs share the embed- prefix.

24 targeted Django tests, 395 full Django tests in 293.032 s and 31 Node tests passed. System check and migration dry run clean. Existing warning about missing collected static files.
