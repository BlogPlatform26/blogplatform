# Simple titles and header backgrounds in the live editor

2026-12-30, U09 with published reader controls. Baseline 2cd781b.

The background form submits one header color even when only the article changes. Pattern and Retro used to replace both gradient stops with that color. They now preserve the existing mode, stops and direction until the first color actually changes. Changing it still produces a solid color. Returning to the original swatch before saving restores the gradient. This cannot recover gradients already lost in older saves.

The live preview now keeps the Retro texture and uses the same factory header, subtitle and article title colors as published pages. Explicit title colors still win. For the default post title on a custom article surface, the editor and server check the selected ink against that surface and use readable body ink or black or white if needed. The fallback is scoped to the post title. Desktop preview colors, restored backgrounds and the fallback on published custom cards change intentionally.

## Evidence

At 320, 390, 768 and 1440 by 900, compared 168 pairs across Simple Pattern, Image and Retro. The 13 fixtures include the saved yellow Pattern palette, explicit title inks, dark backgrounds and actual article-only Django saves. Each width has 13 lists and 29 editor states. The additional four sequences per width change both titles, reset each via visible Shift+Tab focus and Enter, change the article background, then change the header.

- Compared computed child text fill, background layers and opacity. The 52 initial preview/list comparisons had 36 header and 16 post discrepancies before, zero after. All 16 reset pairs matched after the change, up from zero. All 16 manual color changes retained the requested inks in both builds. All 16 article and 16 subsequent header edits matched their corresponding published colors after the change.
- Zero document or local width excess and zero measured overlaps between title and subtitle or between post title and date. The sampled title boxes, fonts, sizes, date properties and editor frame widths stayed identical across builds. Inspected the scrolled 390 by 900 Pattern preview with a long title.
- Final-only checks covered 52 detail pages matching list colors and 16 changes back to the original header swatch. No layout failures in these additional samples.
- On #14283b the default Pattern and Image post titles changed from #3f7f93 to white, raising contrast from 3.343 to 15.039. Retro retained #4a9aa6 at 4.629. Factory paper ratios were 6.467 and 6.029. Image gold and saved yellow header ratios were 5.922 and 8.887.
- No minimum pixel claim on gradients or texture. Retro default header ink on custom #123456 has only 3.915 against the underlying color before texture or subtitle opacity. Check that case separately, including the 0.82 subtitle and explicit color guards.

Django synthetic users logged out and transaction rolled back in memory. Served GET snapshots locally with the profile preview remapped to its rendered page, external scripts and form actions blocked. Interaction ran in the real editor script. Persistence used the Django client. Reset viewport, closed hidden tab and stopped the server.

29 targeted tests, system check, migration dry run, 39 Node tests and 415 Django tests in 197.782 seconds passed. Existing staticfiles directory warning. Explicit seeding separates factory, custom gradient and solid tests from legacy preferences associated with low user IDs. Local evidence in z/work includes simple-headings-{before,after}.json for Django readback, simple-headings-comparison.json for browser aggregates and simple-headings-final-{targeted,check,migrations,node,suite}.txt.
