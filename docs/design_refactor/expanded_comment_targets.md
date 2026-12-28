# Opening a long comment thread

Compared against 8807f64. The preview shows the first five comments. Its link for additional comments was usually only 18 px high and could split into two separate inline fragments. The themed colors for post actions missed this link. Simple Pattern and Studio retained dark link colors over a dark custom article.

The shared link now wraps inside one inline flex box. At 320, 390 and 768 px it measured 48 px high. The same rule covers coarse pointers and devices without hover. On a fine pointer at 1440 px, 18 to 21.333 px became 24 px to keep the target compact. The new focus outline and hover underline intentionally include desktop. Custom Simple and Studio cards use their existing contrast-aware accent. Planine and Ponoćna use existing theme colors on solid surfaces. Magazin keeps its post ink via the new link class. No change to preview limits, destinations or permissions.

## Paired browser checks

At each of 320, 390, 768 and 1440 by 900 px, a signed-in reader visited eight blogs before and after the change. Seven fixtures restricted the reader, including examples with an existing like. The last was an unrestricted control. The first three used #14283b and #ecf4ff. Other samples used factory colors.

| Design | Original contrast at 320 and 1440 | Final contrast at 320 and 1440 | Hover at 1440 |
|---|---:|---:|---:|
| Magazin custom | 13.571 | 13.571 | 13.571 |
| Simple Pattern custom | 4.179 | 13.571 | 13.571 |
| Studio custom | 2.567 | 13.571 | 13.571 |
| Default | 5.782 | 5.782 | 5.782 |
| Dark | 7.192 | 7.192 | 7.192 |
| Ponoćna elegancija | gradient behind translucent surface | 14.493 | 14.493 |
| Planine u magli | 4.282 | 7.354 | 7.354 |
| Magazin | 5.648 | 5.648 | 5.648 |

- Tab from the fifth comment author reached the link. All 32 final focused centers hit the anchor and had a solid outline. Focused contrast matched resting contrast. The former Planine 320 center missed the split text. Its bounding width went from 99.594 to 155.333 px. Inspected the scrolled 320 viewport with both lines enclosed by the focus ring. Other widths and all measured link font sizes matched. The eight separate desktop pointer checks confirmed hover and underline with keyboard focus elsewhere.
- Enter followed the numeric link through the recorded canonical redirect. All 32 pairs reached #comments-detail with seven comments, the seventh long token in the last card and no expansion link. In every final case the top of the discussion was within 100 px of the viewport top when sampled. Long unbroken text in replies five and seven caused no document expansion, local excess above one pixel in sampled containers or intersections between sampled controls and notices.
- On both routes each restricted fixture retained the notice and lacked both a like button and a new comment field. The unrestricted control retained both. The disabled like label and thumb contrast matched. At 1440 their minimum was 6.781. The restriction notice on Ponoćna still has a gradient behind a translucent layer. No exact contrast claim for that notice.
- The regression test checks the five to six boundary, destination, hidden sixth preview comment, expanded content and restricted controls. Browser evidence used Django GET responses from an in-memory copy of the isolated QA database. Logged out the client and rolled back before serving, restarted after editing and disabled submissions. Closed the hidden tab, reset viewport and verified port 8017 free. No physical touch or mutation coverage inferred.

20 targeted Django tests, 394 full Django tests in 177.671 s and 31 Node tests passed. System check and migration dry run clean. Existing warning about missing collected static files. Local z/work/threads-before.json and threads-after.json record routes and redirects. threads-comparison.json contains transcribed aggregates. Test logs share the threads- prefix with targeted, check, migrations, node and suite suffixes.
