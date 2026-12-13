# U08 and U09 settings controls and saved choices

2026-12-13. Browser comparison against ca132bd with an isolated author. The eight panels covered five blog preferences, the template picker, the editor entry and ambience. Viewports were 320, 390, 768 and 1440 CSS pixels wide by 900 high.

## Controls and keyboard

* At the three smaller widths the wrapped settings tabs grew from 41.33 to 48 px high. The previous 1 px shared border between rows gave way to a gap. Sampled short labels grew from 24 to 48 px, avatar actions from 30.33 to 48 px and inputs, selects and save from 37.33 to 48 px. The four selects now have associated labels. The 320 px file inputs and upload actions fit without opening a chooser.
* At 390 the author saved 10 posts and calendar only, then confirmed both on reload. Tab and Enter opened Comments. At 320 the author hid post comments, retained comment permissions, changed visitor widget placement, size and map type and saved a 220-character tagline. All survived reload. No location request or upload was performed.
* Previously Tab from the last design tab jumped straight to Save. All 37 radios used display none. The picker now uses native radio selection, with a visible indicator on the preview and a single highlighted choice. At 390 Tab reached Default, Right selected Dark, Shift+Tab returned from Save and the focused preview settled at y 302.35 to 564.85. Tab and Enter saved Dark. Reload confirmed Dark and the reverse path confirmed Default. This checks picker behavior only.
* Sampled tabs, buttons, labels and cards had no unintended overlap or horizontal excess after the changes. The first design card retained 210 x 294.73, 210 x 294.73, 210 x 295.70 and 180 x 258.20 px respectively. Sampled desktop dimensions and fonts matched. Keyboard outlines, selection, text contrast and long music strings intentionally change on desktop too. The 48 px target adjustments apply through 991.98 px.

## Ambience and validation

The QA library initially had no tracks. Enabling music without a selection previously returned success and turned it off. A visible hint and native validation now direct focus to the switch. Server tests confirm that empty enabled or unavailable selections cannot overwrite earlier values. The user can correct the choice without losing the form in the browser.

A temporary metadata row with a 95-letter unbroken title segment and long artist was tested before and after selection. No audio files were accessed. The row now wraps, including its selected title and credit. Keyboard-accessible selection buttons are named by track and report pressed state.

| Width | Document excess before | Track row excess before | Both after |
|---|---:|---:|---:|
| 320 | 1293 | 1336 | 0 |
| 390 | 1223 | 1266 | 0 |
| 768 | 845 | 928 | 0 |
| 1440 | 292 | 928 | 0 |

When music is off, the controls are still usable. Removing the 0.55 group opacity and darkening the button improved normal selected-row contrast from 2.027 to 7.869 using the measured fill and translucent backing over white. The title kept its 16 px bold font. The switch now leaves about 10 px for its focus ring next to the label. The first 320 px comparison with the empty library also saw a 15.33 px change in available field width as the scrollbar changed.

A rollback-only Django probe reproduced zero returning as 18. At 390 the corrected form saved the selected track at zero using Home and reloaded enabled. Switching off retained the choice and zero on reload. Clearing the choice with music off also persisted. Zero is preserved through normalization and the player default. Visitor-specific volume overrides are unchanged. Playback itself, uploads, and live editor save and error variants remain outside this sample.

## Verification

Reviewed browser crops at 320 (settings), 390 (focus, selected card, music and validation), 768 (long metadata) and 1440 (music panel). No PNG retained. Local z/work/u08-u09-controls- files contain fixture, before, after, comparison and cleanup JSON, plus targeted, node, final-check, final-migrations and final-suite text logs. Values were transcribed from browser output. Five targeted tests, 298 Django tests in 85.248 s and 12 Node tests passed. Django check clean, no migration changes. Confirmed guest, reset viewport, closed the tab and verified port 8017 free. Removed only temporary author 2702 with profile, account status and preferences, and the synthetic track row. Existing security log count and 2673 bio preserved.
