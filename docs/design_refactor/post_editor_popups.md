# U07 post editor menus and link form

2026-12-12, baseline 1436671. The dashboard and standalone create and edit forms now use the same popup sizing and focus rules as box editors, with separate form selectors. The dashboard renders both scopes. The render test checks for exactly one post popup sizing rule in each form. The default and minimal palettes retain their HSL values and correct six broken Croatian names each.

## Evidence

IAB, synthetic draft 297. The paired run reloaded the original templates and editor configuration from Git in memory, then used the restarted QA server with the updated files. The standalone edit comparison covers ten states per width, each 900 CSS px high. The states are heading, font family, size, text color, background color, alignment, bulleted list styles, numbered list styles, link and custom color picker. There were 61 rendered buttons and inputs per width, including disabled controls. The count excludes shadow DOM sliders.

| Width | Palette horizontal excess before and after | Link document excess before and after | Minimum control height before and after |
| --- | --- | --- | --- |
| 320 | 58 to 0 | 24 to 0 | 29.90 to 48 |
| 390 | 6 to 0 | 0 to 0 | 29.90 to 48 |
| 768 | 0 to 0 | 0 to 0 | 24 to 48 |
| 1440 | 0 to 0 | 0 to 0 | 24 to 24 |

All 183 phone and tablet samples reached 48 by 48 CSS px or larger. All 61 desktop control widths and heights and all ten desktop panel sizes matched. The smallest measured gap to a viewport edge was 4.33 px. No final horizontal excess in documents or popup panels, pairwise control overlaps or missed visible control centers. On the other three forms, 48 additional after-only samples of both palettes, numbering and link at these widths matched the control counts and minima and passed the same containment checks.

Compared computed fonts, colors, text fill where available, SVG/path fill, opacity and solid backing stacks on controls and visible child spans, SVGs and paths. Only Insert differed in the paired style arrays. Its white 13 px bold label now has a green #276719 background in place of #53a336, improving contrast from 3.153 to 6.907. List icons sampled #333 on white. The two-tone keyboard outline and Insert color are intentional across widths. On desktop the center column now allows overflow only while a post dropdown is open. The light blue swatch ended at x=1003.66 behind the column edge at 972. Its center is now clickable and closing restores the usual clipping.

## Interaction checks

- 320, Tab from Remove color, Right twice and Enter applied Crvena to the selected text.
- 390, Tab from the local URL to Insert showed a white 2 px outline with a dark inset ring. Enter created an anchor on the selection.
- 768, Right twice and Enter applied lower Roman numbering. Expanded properties exposed Start at and Reversed order at 768 and 320.
- 1440, clicking Svijetlo plava applied the expected HSL background. Undo restored the original paragraph after each formatting exercise. No submission.
- Extra 568 by 320 landscape check found upward menus retaining a bottom offset of 320 px alongside fixed centering. Four intermediate panels collapsed to 1.33 px. Clearing the bottom anchor in the shared rule left all ten panels within the viewport. The size menu scrolled 469 px of content within 223 px. Eight Down keys reached 32px and Enter set the typing style. A small track was visible at the palette foot with equal measured scroll and client widths of 172 px.

Inspected scrolled viewport images in the browser output for the four standard widths and landscape. No standalone image export. The final bottom-anchor adjustment preserved all 40 standard states' panel sizes, node dimensions and style arrays. Local evidence in z/work/u07-popup-{fixture,before,after,comparison,cleanup}.json contains transcribed measurements and comparisons. Full browser node arrays were session-local. The synthetic user and draft were removed after logout, guest check, viewport reset, tab close and verified shutdown. Owner 2673 was unchanged.

Django check clean, no migration changes and 280 tests passed in 65.544 seconds. Local logs in z/work/u07-popup-final-{check,migrations,suite}.txt.

Still open are mixed selections and long content, persistence of advanced formatting, additional autosave cases, publication, scheduling, trash and cancel flows. This check covers post menus. It does not extend box editor acceptance to landscape or establish full U07 or design acceptance.
