# Post signatures and enlarged forest dates

2027-01-02, U05 against 5332340. The [profile follow-up](sunset_cloud_forest_profiles.md) showed two problems below the post title. The Premium gradient used the same purple and yellow stops on both dark and light backgrounds. A larger month could also push the year out of the article on phones.

## Published date

On Šumska svjetlost at 320 by 900, minimal inline at scale 170 occupied 242.23 by 40.40 px in a 162.67 px header. The year extended 71.56 px beyond the header and only the first two digits were visible in the scrolled viewport. It now occupies its own row at the original 20.4 px font size. The date measures 162.67 by 92.17 px.

The existing [enlarged date layout](scenic_enlarged_dates.md) now applies to this design above scale 100. It allows wrap between parts through 575.98 px and replaces slash separators with spacing through 430 px. In the 422 paired views, local header excess fell from 32 to zero and dates with a part beyond the header from 24 to zero. Both builds had zero horizontal document excess and no measured sibling overlaps beyond 1 px.

The factory solid date uses #354b32 on #f5fbef, including the year at full opacity. The ratio is 9.042 on plain paper and 7.697 over the 10% accent tint. The original year used #7ea06c at 0.72 opacity. Custom solid #123456, duo and gradient controls retained their own child fills and effects. The scale 120 custom inline control also benefits from wrapping. Custom contrast is outside the factory result.

## Signatures

The visible author link has fixed theme colors even when the saved article paper changes. The signature now gives the surrounding label and timestamp matching opaque paper, and selects the Premium gradient and crown for that paper. The shared rule replaces the previous desktop-only sunset backing, expanding the 3 px shadow to 4 px. Color, focus, shadow and year opacity changes intentionally include desktop. No calendar, profile settings or editor changes.

| Design | Signature paper | Label and time | Link | Premium minimum | Crown |
|---|---|---:|---:|---:|---:|
| Zlatni horizont | #1b0d07 | 13.600 | 13.256 | 15.808 | 16.222 |
| Iznad oblaka | #fff7fc | 5.513 | 8.190 | 6.413 | 6.413 |
| Šumska svjetlost | #f5fbef | 5.499 | 9.042 | 6.402 | 6.402 |

## Browser comparisons

- 130 guest list and detail pairs at 320, 390, 768, 1440 and 1920 px. Ordinary and Premium names, long names with saved dark and light paper, plus a Planine control.
- 292 additional forest pairs. All ten styles at 100 and four custom controls used 320, 390, 768 and 1440. All ten at 170 used 320, 360, 390, 430, 431, 575, 576, 768 and 1440. Height was 900 CSS px throughout.
- Of 5,960 original rectangles, changes were confined to 60 phone views through 430 px. In 20 views at 320 or 360 the taller header moved the article and actions down. Date parts were matched by text to account for the narrow separator rule. Font metrics were preserved. All 2,536 sampled final fills met 4.5 on the affected signatures and factory dates. The check used actual child text fill, opacity, composited backgrounds, SVG fill and 101 sRGB samples per gradient segment.
- Shift+Tab from the like button reached the author on nine list fixtures at 390 and 1440. Nine hovered desktop links retained keyboard focus. All 27 pairs passed center hit and focus-visible checks, with 360 matched rectangles and 117 final contrast readings. No forms submitted. Inspected scrolled 320 and 390 viewports and a 1440 forest article crop.
- Rapid resizing produced 17 transient like-button background differences on Zlatni horizont and Planine. All 20 fresh 320 and 390 pairs matched for button paint and geometry. The original templates and mappings for this supplemental check were restored in memory only.

The local signature-5332340- files include sigPre.json, sigPost.json and sigOld.json manifests, fixtures.py, comparison.json (transcribed browser aggregates) and post-* test logs. GET snapshots came from an in-memory backup of the isolated QA database with rollback. Servers were restarted for template changes and stopped. Hidden tabs closed and viewport restored.

Passed 26 targeted tests, 448 Django tests in 233.314 seconds, 44 Node tests, system check and migration dry run. Existing collected staticfiles directory warning. Other photographic backgrounds and interactions remain separate.
