# Dates and titles on customized photo themes

2026-12-29 against c858fd3. Changing article text or background disabled the compact date panel on five photographic designs. The Stara aleja year fell to 0.72 opacity above the photograph. Changing article background also removed the heading panel on three themes. Both panels already have their own opaque surfaces.

Date ink and backing now depend on the date style, effect and both date colors. Changing any of these still releases the panel to the author. The separate title panel follows the title color. Stored preferences, article backgrounds, live editor code and the strict factory-only helper are unchanged. This supersedes the older expectation that changing the article background alone removes the Alley date panel.

## Paired measurements

Signed-in list and detail pages at 320, 390, 768 and 1440 by 900 CSS px. Ten settings per design comprised factory, primary date color, ribbon, gradient, dark article, body text color, cream article, and a dark article with a secondary date color, title color or ribbon. Each row gives the minimum contrast of the changed elements using rendered child fill and local opaque background. Pre-change photos have no single dependable contrast ratio.

| Design | Changed dates | Date minimum | Changed headings | Heading minimum |
| --- | ---: | ---: | ---: | ---: |
| Ponoćna elegancija | 32 | 10.711 | 0 | — |
| Ružičasti vrt | 32 | 6.584 | 32 | 6.584 |
| Staza prema vrhovima | 32 | 8.888 | 32 | 14.186 |
| Mistično jezero | 32 | 10.851 | 32 | 15.557 |
| Stara aleja | 32 | 8.334 | 0 | — |

All 400 pairs had zero measured document and local horizontal excess, date-part overlap or date/title overlap. The date shell dimensions, heading heights, fonts and sampled Like button styles remained stable. Compact inner date widths, ink, year opacity and title backgrounds intentionally change on desktop too. The 160 control pairs with factory or separate date settings and factory article colors retained all measured values. Explicit date and title choices in combined cases retained their corresponding element styles. Inspected Stara aleja at 390 by 900 before and after.

Tab from Unlike reached Comments with visible focus and a reachable center in all 20 paired dark detail views with custom titles. In 20 supplemental dark detail previews a test stylesheet marker for the live date editor restored the pre-change date measurements. This checks the CSS guard only. No live editor interaction or form submission. The initial keyboard probe requested a route outside the supplemental set and got a QA 404. The corrected probe used the available custom-title fixtures. Closing the hidden error tab was blocked by the browser. The measurement tabs were closed and viewport reset. Django logged out and rolled back the in-memory QA fixtures before serving GET snapshots. The local server restarted after the change and was stopped after testing.

Three focused tests, system check, migration dry run, 411 Django tests in 218.232 seconds and 36 Node tests passed. Existing collected staticfiles directory warning. Evidence under z/work includes custom-date-{paired-before,overrides-before,after}.json, custom-date-comparison.json (transcribed browser aggregates) and custom-date-final-{targeted,check,migrations,node,suite}.txt.

Explicitly chosen colors and gradients may still have weak contrast. This does not certify all choices, live preview, physical touch or the wider journey matrix.
