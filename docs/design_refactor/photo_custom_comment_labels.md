# U05 custom photo comment headings and reader notices

On 2026-12-29 at 4de9063, changing the article palette removed the solid backing of comment headings and some notices even though their text still used the theme colors. The scrolled 390 by 900 Stara aleja viewport showed the restriction message directly over the photograph. CSS fallback colors alone cannot establish its actual contrast.

The local panel now uses validated saved colors with a black or white fallback for weak ink. When only the text changes on the translucent defaults of Staza prema vrhovima and Mistično jezero, their opaque comment cards provide the backing. Ružičasti vrt retains its separate notice panel. Factory settings, stored colors, date and title guards remain unchanged.

## Paired browser results

Four themes at 320, 390, 768 and 1440 by 900 CSS px. Dark articles used signed-in list, liked detail and restricted detail. Gray, cream, text-only and factory samples used signed-in, restricted and guest detail. Each had a populated thread. Django rendered GET snapshots from an in-memory backup of the isolated QA database, logged out and rolled back. No live form submissions. The local server restarted between versions.

| Measurement | Before | Final |
| --- | ---: | ---: |
| Headings over photos out of 240 | 192 | 0 |
| Notices over photos out of 144 | 84 | 0 |
| Lowest heading and notice contrast on all fixtures | Unbounded over photos | 4.689 |
| Views with horizontal document or local excess or measured overlaps | 0 | 0 |

An intermediate check still found 40 labels over photos on the two translucent defaults. The final Trail text-only sample had white on #2a2119 at 15.789. Across mobile and desktop the 192 changed headings and 84 changed notices intentionally use local ink and backing. All 192 heading widths and 63 notice widths changed to fit text. Label heights and font sizes held. All 48 factory pairs retained the measured label styles. Re-inspected the scrolled 390 Stara aleja viewport.

On the four dark photo fixtures, Comments to Edit, Enter to the field, Tab to Save and Cancel and Enter back to Edit reached 160 visible focus stops per version with no missed centers. Focused ink, icon fill, outlines and dimensions matched. Background and opacity samples during button transitions varied. The initial 180-view check of 15 palettes found Like or Unlike and Comments text and icon contrast at least 4.689. On the final dark detail pages of the four photo designs, Simple Pattern, Simple Image, Simple Retro and Studio, the desktop pointer reached all 56 targets including Delete without activation. Lowest settled text or pseudo-element icon contrast was 4.689 on Cancel. Studio required a settled scroll recheck for the first Edit center and Unlike hover.

32 targeted tests, 411 Django tests in 187.197 seconds and 36 Node tests passed. Check and migration dry run clean. Local z/work evidence includes u05-actions-{baseline,after,final}.json, photo-custom-comparison.json (transcribed browser aggregates) and photo-custom-final-{targeted,check,migrations,node,suite}.txt. Hidden tab closed, viewport reset and server stopped.

The custom Stara aleja date looked faint in the same viewport. Investigate separately with explicit date overrides and live preview guards. Other palettes, physical input and untested states remain open.
