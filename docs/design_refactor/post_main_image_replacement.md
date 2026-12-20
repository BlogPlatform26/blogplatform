# U07 main image replacement and interrupted writes

2026-12-20. Baseline 8c781f7. Both editors now offer a labelled replacement input next to an existing main preview. A rejected edit displays the saved preview and prompts for file selection again. Choosing removal and replacement together raises a field error. The dashboard and standalone creation and edit routes save the post, tags and gallery in one database transaction.

## File lifetime

Before the repair, a forced tag failure left a new file without a row, and a successful replacement left the old file behind. In the repeated probe the failed replacement kept main.svg and removed the newly written photo4.png. Success kept the replacement and retired main.svg. New file cleanup uses storage's returned name and checks both main and gallery references after rollback. Old files retire after commit with the same reference check. A shared file survived replacement. A second gallery save failure preserved the original files and rows. Standalone creation also rolled back on tag failure.

Cleanup is best effort. Process termination, storage failure before returning a name, overwriting storage, unavailable reference checks, outer transaction rollback and concurrent changes are outside this evidence. No historical cleanup was run.

## Browser evidence

16 paired route and width samples in a hidden browser at 320, 390, 768 and 1440 by 900 CSS px. Standalone and dashboard new and edit forms had zero document and sampled local horizontal excess and no sampled control intersections. Existing sampled fonts, actual text fill and backing chains matched. At 1440 all sampled existing rectangles matched. The new picker, keyboard outline and validation feedback in the edit forms are intentional desktop additions.

| Edit route | Picker widths in viewport order | Picker heights | Error heights |
| --- | --- | --- | --- |
| Standalone | 194 / 264 / 217 / 234 | 48 / 48 / 48 / 30 | 59 / 39 / 39 / 39 |
| Dashboard | 218 / 189 / 313 / 313 | 48 / 48 / 48 / 30 | 39 / 59 / 39 / 39 |

Below 286 px of available grid width the picker takes a separate row, moving later fields down by 79 px in the paired edit samples. At 320 the new forms also measured 52 px taller than this run's baseline. Unchanged standalone edit baseline readings varied by that same amount (1949 and 2001 px). Earlier new form heights of 1446 and 1699 match the final readings. Exact 320 height stability remains unconfirmed.

Picker and label use 12.8 px #212529 on white. Linked errors use 14 px #842029 on white. Tab from the removal checkbox reached the input with a solid 2 px #084298 outline in both editors at all widths. Center hit testing passed after scrolling settled. Visually inspected viewport crops of standalone focus at 320 and dashboard rejection at 390.

A damaged PNG at 320 preserved the original preview and both gallery items. Standalone retry at 390 saved qa1.png. Dashboard rejection at 320 retained qa1.png and retry saved qa2.png. Reopening the draft showed each replacement and both gallery items. Standalone creation at 320 saved qa3.png as a draft. Synthetic in-memory database and storage, locmem mail, deletion submissions disabled. Logged out, reset viewport, closed test tabs and stopped port 8017 servers.

## Checks and local evidence

19 targeted and 343 full Django tests passed (full run 116.949 seconds). All 16 Node tests passed. System and migration dry-run checks clean.

Local files in `z/work` include `u07-main-{before,after}.jsonl`, `u07-main-comparison.json` (transcribed browser readings), `u07-replacement-{baseline,after}.json` and `u07-main-{red,targeted,check,migrations,node,suite}.txt`. Prior 320 readings are in `u07-actions-comparison.json` and `u07-gallery-comparison.json`.
