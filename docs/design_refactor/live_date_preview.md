# Live editor date preview

2026-12-29, U09. The live editor installed a stylesheet even when date settings were untouched. This disabled the published photo panel and replaced readable date colors on Simple cards. The editor now uses the same scoped date rules as the blog for the five photo designs below and the three Simple designs. Unsaved article background changes recalculate the Simple date colors. Changing either color, style or effect keeps the existing manual preview. Size alone retains the default contrast treatment.

## Paired browser evidence

The outer editor viewports were 320, 390, 768 and 1440 by 900. The actual iframe layout widths were 320, 320, 1345 and 1345 respectively. Their scaled display widths were 255, 320, 703 and 1037. This measures the editor's own preview, separate from standalone blog pages. Inspected the scrolled 390 by 900 Stara aleja viewport after following the preview link.

For each of six designs, two saved configurations and four widths, measured initial load, a style change and keyboard reset before and after the patch. The first configuration used factory date controls and switched to ribbon. The second started with ribbon, #aacfef and 120% and switched to classic vertical. Shift+Tab from the style selector reached the visible reset focus indicator and Enter restored factory date parts in all 48 final paths. The 72 manual states retained every sampled value. The 72 initial or restored default states gave the following results on article colors #14283b and #ecf4ff.

| Design | Before | After, minimum contrast |
| --- | --- | --- |
| Stara aleja | Photo | 8.334 |
| Ružičasti vrt | Photo | 6.584 |
| Staza prema vrhovima | Photo | 8.888 |
| Mistično jezero | Photo | 10.851 |
| Ponoćna elegancija | Photo | 10.711 |
| Simple Pattern | 2.568 | 11.583 |

In all 60 photo cases the date now has an opaque panel. No ratio was assigned over the old image. For Simple cards the measurement composites the 12% tint over the article and accounts for text opacity and actual child fill. Twelve additional paired Simple Pattern states changed the article color without saving. Minimum contrast rose from 2.088 to 5.335 on #fff6df, 1.154 to 4.820 on #777777 and 2.568 to 11.583 on #14283b. Another 24 final-only states on Simple Image and Retro with the same three backgrounds had a minimum of 4.689.

Across 156 pairs the measured date shell, child dimensions, fonts, heading samples and frame widths stayed unchanged. Desktop preview ink, year opacity and inner photo panels changed intentionally. No document, form, date or sampled local horizontal excess or date-part or title overlap was detected, including the 24 supplemental states. Custom colors may still be unreadable by choice.

## Reproduction and limits

Django served rendered owner editor and preview GET snapshots from synthetic fixtures in an in-memory copy of the isolated QA database. Each owner was logged out and fixtures rolled back before serving. Only the frame route was remapped locally and CSRF fields removed. The browser exercised the actual editor script. External scripts and form actions were blocked, so the frame's Bootstrap-dependent behavior and browser saves were outside this run. The server was restarted after template changes. The editor script URL was versioned after observing stale code. Closed the measurement tab, reset viewport and stopped the server.

21 targeted Django tests, system check, migration dry run, 412 Django tests in 192.656 seconds and 38 Node tests passed. The existing missing collected staticfiles directory warning remains. Local z/work evidence includes live-dates-verified.json, live-date-comparison.json (transcribed browser aggregates) and live-date-final-{targeted,check,migrations,node,suite}.txt.

Follow up independent live title changes, other palettes, reader states, gradient pixels and device testing. U08 and the wider 37-design and U01–U12 matrix remain open.
