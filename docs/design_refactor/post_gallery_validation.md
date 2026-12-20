# U07 gallery uploads and retry

2026-12-20. On 213a656 a 390 px direct edit saved a damaged PNG between two good files. Reopening showed three new previews with natural widths 4, 0 and 4. All three gallery forms accepted six files. A simulated storage failure left a new dashboard post in the database.

## Changes

The dashboard new and edit forms and the direct editor validate each file before writing. The five-image limit applies to new files in one submission across pickers. Previously saved gallery items stay available. Size uses the configured image limit. The error identifies the rejected item by position and asks the author to select files again. The initial file field references the error and the dashboard announces it once. Direct creation still uses its single main image field.

The dashboard creation path now shares the edit transaction for the post, tags and gallery records. Storage outside the database may retain an unreferenced file after interrupted writes. Main image replacement, orphan cleanup, concurrent edits and session loss remain separate checks.

## Browser evidence

Hidden browser, 900 px viewport height. Four widths in the order 320, 390, 768 and 1440 px. Compared three normal forms before and after, then checked twelve rendered error states. Document and sampled local horizontal excess and control intersections were zero. Normal sampled fonts, fills and backing chains matched. The shorter edit hint reduced both 390 px forms by 13 px. All other normal samples matched, including desktop. The new validation and messages intentionally apply at all widths.

| Form | Error widths | Error heights |
| --- | --- | --- |
| Direct edit | 194 / 264 / 217 / 355 | 59 / 39 / 59 / 39 |
| Dashboard edit | 218 / 288 / 500 / 500 | 39 / 39 / 20 / 20 |
| Dashboard new | 218 / 288 / 500 / 500 | 59 / 39 / 20 / 20 |

The message uses 14 px text with 4 px above and 8 px below. At 390 px actual child fill was #842029 on white. Inspected the direct error in a 320 px viewport crop. The file input retained #212529 on white and 48 px height through tablet, 30 px on desktop.

At 390 px a damaged second file retained the new title and body. Selecting two valid files returned to drafts. Dashboard edit rejected six files and kept all previews. Direct edit rejected the damaged second file. Retrying at 320 with two valid files preserved the three originals and added two readable previews. Browser deletion submissions were disabled. Synthetic local files, memory storage and database, locmem mail, port 8017. Signed sessions logged out, temporary tabs closed, viewport reset and servers stopped.

## Checks

System check and migration dry run clean. All 13 targeted tests, 16 Node tests and 337 Django tests passed. Full suite took 159.830 seconds. The runner warned about absent collected staticfiles. Local browser checks used application static sources. Django tests also cover exact-limit order, oversize rejection on an autosaved draft, pending deletion preservation and database rollback.

Local files under `z/work/u07-gallery-` use suffixes `before.jsonl`, `after.jsonl` (intermediate), `final.jsonl`, `comparison.json` (transcribed browser measurements), `red.txt` and `final-{targeted,check,migrations,node,suite}.txt`.
