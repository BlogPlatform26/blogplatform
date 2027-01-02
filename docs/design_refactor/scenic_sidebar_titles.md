# U05 post headers when sidebars return

2027-01-02 against 0470823. The [sunset and cloud fix](sunset_cloud_date_wrapping.md) now shares the existing six-theme guard for enlarged dates. The four additional themes let long words break and reserve space for titles before placing a date next to them. No scale or color preference changed.

## What failed

A continuous title extended underneath the date on Vodopad u magli at 1440 px. At 992 px even the short title exceeded its own column in three designs, though the text could still fit in the gap. Document width and sibling rectangle intersections both missed the text overflow. We compared the title's scroll and client widths directly.

| Design | Views with title excess before, out of 70 | Short title required / available px at 992 | Long title excess px at 1440 |
| --- | ---: | ---: | ---: |
| Šumska svjetlost | 24 | 86 / 78 | 958 |
| Vodopad u magli | 20 | 93 / 93 | 944 |
| Nebeski mir | 26 | 86 / 69 | 967 |
| Planine u magli | 26 | 86 / 69 | 967 |

The pixel columns use minimal inline dates at scale 170. All 280 final titles fit. Header excess above 1 px fell from 80 cases to zero and any local excess above 1 px from 96 to zero. No measured document excess, escaping date parts or sibling intersections above 1 px on either side.

## Browser comparison

The hidden browser loaded guest lists and details for synthetic Premium authors, December 19, 2026. Each theme used Pozdrav with inline 100, inline 170 and corner tag 170, then NaslovBezRazmaka repeated six times with classic vertical 100 and inline 170. Widths were 320, 390, 576, 768, 992, 1024 and 1440 at height 900.

Across 4,272 matched elements, measured fonts, child text or SVG fill, opacity, gradient and backing colors stayed equal. No geometry changes at 320 or 390. All 80 long-title cases from 576 upward reflowed. At 992 and 1024 the two enlarged short-title cases per theme and route also moved the date to its own row, including narrow columns where the short word barely fit. These 32 changes preserve space for a readable title. This desktop reflow is intentional. All 24 short-title views at 1440 retained geometry.

Shift+Tab from the reaction button reached the author on all four lists with inline 170 at 320, 390, 768, 992 and 1440. All 20 pairs had visible focus. Three initial 320 center checks came before the link scrolled into view. Repeating those checks tracked scroll position and confirmed the center hit in each case. Inspected before and after header crops on Nebeski mir at 992 and Vodopad at 1440, plus final scrolled Planine viewports at 320 and 390. No form submission.

## Verification

The render test checks long-title wrapping on both routes, including Default which already has its own wrap rule. An initial assertion incorrectly excluded Default. Only the six scenic themes in this test receive the 7rem flex rule. All 18 targeted, 448 Django and 44 Node tests passed. System check and migration dry run clean. Existing missing staticfiles directory warning.

Fresh GET snapshots used a read-only backup of the isolated QA database in memory with transaction rollback. Both servers stopped, tabs closed and viewport reset. Local z/work/side-title-0470823-* includes paired route manifests, fixture source, transcribed comparison totals and verified test logs. Other backgrounds, optional content, roles and wider journey checks remain separate.
