# Photo post headings in the editor and on published pages

2026-12-29 against b7a6acd. The browser showed Georgia at the theme's responsive size even after choosing Verdana at 37 px on Stara aleja, Ružičasti vrt, Staza prema vrhovima and Ponoćna elegancija. The same issue affected saved lists and details. Mistično jezero already honored both fields. The five cards now share a heading with independent font and size flags. The theme still controls typography at its default values. Color changes and resets also toggle the factory panel on Ružičasti vrt, Staza prema vrhovima and Mistično jezero.

## Browser evidence

Compared 220 pairs at 320, 390, 768 and 1440 by 900. Each width included five themes, both factory titles and saved Verdana 37 px #aacfef, on #14283b article settings with #ecf4ff body text. Used a long unbroken title segment and a separate h4 in the article. The 140 editor pairs include initial load, successive size, font and color edits from factory and keyboard reset from both configurations. The other 80 pairs cover list and detail pages.

- Mismatched font or size fell from 64 to zero in the editor and 32 to zero on published pages. All 20 edited configurations matched their saved preview counterparts. Shift+Tab reached visible reset focus and Enter matched the initial factory heading in all 40 cases. Twelve missing reset panels were restored.
- Final reset contrast on the opaque surfaces was 8.334, 6.584, 14.186 and 15.557 respectively for Stara aleja, Ružičasti vrt, Staza prema vrhovima and Mistično jezero. No single ratio claimed on the Midnight photo tint or for deliberate custom colors.
- Zero measured document, local form and post excess or heading overlaps. Date and form samples stayed identical. Published factory titles and article h4 samples were unchanged. Explicit font and size settings intentionally change desktop headings and wrapping.
- An intermediate build shrank the desktop frame from 1345 to 1330 when a temporary scrollbar appeared. Using the editor's declared 1360 px desktop width as the minimum stabilized all 768 and 1440 previews. The two phone previews use 320 px. This intentionally changes viewport-relative text within the scaled preview. The article h4 went from 30.943 to 31.2 px on Stara aleja and 29.597 to 29.92 on Staza prema vrhovima in 28 wide editor states. Inspected scrolled 390 by 900 Ružičasti vrt previews with the large title and after reset.

Django rendered synthetic authenticated GET snapshots in memory. Preview iframe routes were remapped locally, forms blocked and external scripts excluded. Browser checks used the actual editor script. Saved settings were seeded. Fixtures were logged out and rolled back. Restarted after edits, rechecked editor after the final editor-only width adjustment, closed the tab, reset viewport and stopped the server.

22 targeted tests, system check, migration dry run, 39 Node tests and 413 Django tests in 148.313 seconds passed. Existing collected staticfiles directory warning. Evidence in z/work includes live-titles-{before,stable}.json, photo-title-comparison.json (browser aggregates) and photo-title-stable-{targeted,check,migrations,node,suite}.txt.
