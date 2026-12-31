# Reading articles on dark photographs

2026-12-31. U05 and U07 compared with 922668f. A signed-in synthetic reader viewed lists and details in four themes at 320, 390, 768 and 1440 by 900 CSS px. Four additional custom detail fixtures per width tested the guard. Django rendered the sanitized article on an in-memory copy, signed out and rolled back before the local server served read-only snapshots. The server restarted between template versions.

## Change and browser evidence

The old surfaces depended on photographs or gradients in all 32 factory pairs. In the first three themes, links changed from #0d6efd to #0a58ca on hover at 390. The small blue outline was difficult to see. There is no single measured baseline ratio across those images.

The article now uses the theme's dark solid background with 6 px of extra paint around the text so the focus outline has a stable background. This deliberately affects desktop too. The remainder of the card retains its photographic treatment. These ratios use computed child text fill and the solid background at 320 on the list.

| Theme | Background | Paragraph | Ordinary link | Bold heading link |
| --- | --- | --- | --- | --- |
| Mistično jezero | #2a123e | 14.334 | 13.890 | 13.890 |
| Staza prema vrhovima | #2a2119 | 12.522 | 11.695 | 11.695 |
| Ponoćna elegancija | #090f1c | 14.615 | 14.493 | 14.493 |
| Neonski grad | #0b081d | 16.168 | 13.756 | 18.198 |

Across the factory pages ordinary links, linked headings and long list links reached at least 11.695. The quoted source stayed at 8.230. Across 48 pairs all 624 font and rectangle measurements matched. Main titles, quotes and the author's explicitly colored span stayed unchanged. No document or sampled local overflow, escaped links or overlap of adjacent article blocks.

Stored body or background overrides disable the new surface. All 16 custom pairs retained their original measurements. Those cases used injected preferences for compatibility. The live background editor is limited to Simple themes. Existing rendering of arbitrary stored overrides remains outside this result. Tests cover a separate title override and styled text inside a link.

## Interaction

On all four factory lists at each width Shift+Tab moved from the heading to the paragraph link. Tab then traversed the heading, quoted source and long list link. The pointer moved over each focused link. All 64 checks registered focus and hover with a 2 px outline, 2 px underline and no horizontal document movement. Inspected scrolled 390 Mistično and Neon and 320 Ponoćna. Rechecking the [Asfaltni source](quoted_sources.md) at 320 and 390 after scrolling settled confirmed focus and hover on both builds. No link activation or physical touch claim.

## Validation

46 targeted tests, 423 full Django tests in 165.444 seconds and 42 Node tests passed. System check and migration dry run clean. Existing missing collected staticfiles warning. Hidden tabs closed and viewport reset. Server stopped and port 8017 verified free. Local z/work/photo-body-922668f-{before,after,comparison}.json contains the scenarios and transcribed aggregates. Logs use the same prefix.
