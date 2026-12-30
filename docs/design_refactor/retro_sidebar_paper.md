# Simple Retro sidebar on custom paper

2026-12-30. U05 and U09. The transparent Retro column shares the article paper. With navy #14283b the profile was legible but the month, navigation and archive still used brown. The editor also forced the title size onto both arrow glyphs.

## Change and scope

Use the existing reader ink for weekdays and archive links on custom paper. Resolve the factory box heading against that paper, preserving explicit title choices. Remove the translucent white tint on custom paper so the arrows share the title backing. Keep the published arrow size in the preview and recalculate sidebar styles when switching paper or resetting titles. Bump the script version because the earlier cached editor still rendered 13 px arrows. Archive hover and focus use the profile accent and an underline. Keyboard focus uses the readable profile ink, with room for the archive outline when scrolling.

The new colors, outlines and custom arrow background apply intentionally on desktop too. The factory resting appearance and published font sizes stayed unchanged. The two editor arrow glyphs changed from 13 to 20 px in 96 preview states. No measured box size, frame width or local scroll delta changed. No changes to calendar navigation or saving.

## Browser verification

Compared 144 pairs at 320, 390, 768 and 1440 by 900. Each width covered six lists, six details and six live previews in four states each. Used factory and navy paper, each with a standard author, explicit #bf7040 headings or Premium. Checked eight visible elements per state including the first weekday, post day and today. Frame widths were 320 on phones and 1360 on tablet and desktop.

- In 44 navy states with default headings the old month ink disappeared. Calculated contrast on navy rose from 1.934 for the month and archive title, about 1.203 for the arrows over a 26% white tint, 2.370 for weekdays and 2.199 for the archive link to 15.039 each. The linked day and today stayed at 5.098 and 6.297. Calculations use child text fill and actual CSS layers with rounded sRGB composition. Explicit owner choices are preserved and may have low contrast.
- All 24 details and 72 initial, switched or reset previews matched the equivalent list for sampled fills, backing, opacity and font. All 24 manual #346598 selections and 32 states with explicit saved headings retained the selected month ink. Shift+Tab reached the box reset with visible focus and Enter restored the default for the current paper in 24 sequences.
- No document or measured box overflow or intersections among sampled elements. Narrow calendar regions retained their intentional 114 px horizontal scroll. At 1440 the date link remains 26 by 36 and arrows 30 by 30. At the three smaller widths both are 44 by 44. This check covers existing sizes only.
- Verified 12 visible keyboard stops for both arrows and the archive on navy. At 320, 390 and 768 the archive bottom previously reached about 900 px, clipping the external outline. A 16 px scroll margin leaves the bottom at about 884 px. Repeated 48 standard list, detail and editor states after this final spacing change with no sampled differences. Inspected the 390 scrolled arrow before and after and the 320 scrolled archive including its complete focus ring. Confirmed hover on the previous arrow, linked day and archive across both papers and all four widths. Three arrow samples combined focus and hover.

Used authenticated Django snapshots in memory with logout and rollback, remapped preview routes and blocked submissions and external scripts. Restarted the QA server after template edits, stopped it and reset the viewport. An intermediate editor reload with a section query failed on the QA snapshot server. Added that GET mapping locally and verified with a fresh tab. Closing the error page was blocked. The final QA tabs closed normally.

56 targeted tests, system check, migrations dry run, 41 Node tests and 417 Django tests in 207.247 seconds passed. Existing staticfiles directory warning. See z/work/retro-sidebar-comparison.json for browser aggregates, retro-sidebar-{baseline,verified,margin}.json for fixtures and retro-sidebar-verified-{targeted,check,migrations,node,suite}.txt for checks. Other sidebar content and themes, arbitrary owner choices, physical devices, gradients and the wider acceptance matrix remain open.
