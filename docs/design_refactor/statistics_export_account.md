# U08 statistics, export and account navigation

2026-12-13. Compared with 3dcc087 in the same isolated database and browser at 320, 390, 768 and 1440 CSS pixels wide by 900 high. This is partial U08 evidence.

## Empty and populated statistics

Two temporary authors had zero and four posts respectively. The second sample included a draft, a short post and 98-character unbroken quiz and poll titles. Published views totalled 91. Long titles now wrap and the outer column reserves space for the Bootstrap row gutter. Both the document and statistics wrapper have zero horizontal excess after the change.

| Width | Empty document before | Populated document before | Populated quiz text excess before | Populated table scroll after, categories / posts | Minimum date gap after |
|---|---:|---:|---:|---:|---:|
| 320 | 12 | 1246 | 1288 | 212 / 135 | 12.10 |
| 390 | 12 | 1176 | 1218 | 142 / 65 | 28.21 |
| 768 | 12 | 798 | 840 | 0 / 0 | 115.15 |
| 1440 | 12 | 892 | 934 | 0 / 0 | 143.20 |

Both phone tables keep local scrolling. At 320 ArrowRight moved the first region, Tab reached the second, and Right moved it as well. Both reached 40 px while document scrollLeft stayed zero. The focused posts table showed the comments column. The inner date track reports 15 px from centered endpoint labels within the padded chart. The live row uses the reserved 12 px gutter. No overlap appeared among sampled dates, headings, badges, titles and mini-item children.

Computed text fill over the darker gradient endpoint improved from 4.482 to 6.863 for KPI copy and 4.424 to 6.676 for live help. These are endpoint bounds. Title fill stayed #212529 on white at 16 px weight 600. Sampled fonts and backings matched on all widths. Desktop intentionally gains the 12 px inner gutter, wrapping and darker secondary text. The 1281.94 px outer width stayed fixed. The populated panel grew from 2713.94 to 2842.60 px, the empty panel retained its height.

## Export and account

The first GET route for /blog/settings/export-posts/ resolves to blog.view_handlers.post_export_views. At 390 the visible export link emitted a download event and the server returned 200. Separate in-memory ZIP checks for both accounts found index.html and README.txt, plus four HTML entries including the draft only for the populated owner. CRC checks passed. The copy no longer promises JSON or CSV. No media fixture was used.

Across all widths including desktop, security action links, confirmation inputs and actions grew from 37.33 to 48 px. The password toggle grew from 44 to 48 px wide within the same group with its shared 1 px border. The security and confirmation controls had no horizontal excess or unrelated overlaps. Text stayed at 16 px weight 400. Autofilled fields measured black on #e8f0fe. Export text on white improved from 4.501 to 8.008. At 390 four Tabs from the confirmation field reached Odustani with a visible blue outline. Enter returned to security. The support copy follows the existing deactivation handler.

The deletion URL raised ImportError on GET because the delegated view was absent. The authenticated page now explains the unavailable action and provides a return link, verified at 390. POST returns 405 in tests. No deletion request or recovery workflow has been implemented. Actual deletion confirmation remains open. Neither account action was submitted through the browser. Both QA users were active without pending requests before fixture cleanup.

All five settings links selected the expected panel. Document, panel and sampled controls had zero horizontal excess at all four widths. The smallest sampled tab, select or submit targets were 41.33 px in security and 37.33 px elsewhere. Keep their touch and focus review open.

## Evidence

Inspected browser crops from 900 px high viewports at 320 (focused table), 390 (empty KPI, chart, long quiz, export, deactivation and cancel focus) and 1440 (long quiz). No standalone PNG retained. Local z/work/u08-stats- files include fixture, before, after, comparison and cleanup JSON plus node, final-check, final-migrations and final-suite text logs. Browser metrics transcribed from CUA. Three targeted tests and all 295 Django tests passed (81.066 s full suite), 12 Node tests passed, check clean, no migration changes. Test accounts and four temporary posts removed, existing audit count and owner 2673 bio preserved. Guest confirmed, viewport reset, tab closed and port 8017 verified free.
