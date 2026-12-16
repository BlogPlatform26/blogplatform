# Discovery filters and navigation

2026-12-16, baseline 6a47160. The home feed now uses the same category and tag links for featured, all and following posts. Choosing one keeps the other active constraint, uses the selected feed and starts at page one. Clearing removes both constraints and keeps the feed. A tag found in search opens all posts bearing that tag, including posts outside the featured selection.

## Paired browser measurements

A local GET harness rendered the actual templates before and after a server restart. It used the existing synthetic author and posts, a long unbroken category supplied in memory, a populated tag, and a reader context for the following layout. Featured and tag search used guest layouts. The browser did not sign into an account. All 12 pairs use 900 px viewport height.

| Measurement in CSS pixels | 320 | 390 | 768 | 1440 |
| --- | ---: | ---: | ---: | ---: |
| Following filter bar horizontal excess before | 449 | 379 | 121 | 105 |
| Following main column excess before | 436 | 366 | 109 | 93 |
| Following clear link left edge before | 715.01 | 715.01 | 722.97 | 1051.01 |
| Following clear link left edge after | 220 | 290 | 555.38 | 899.33 |
| Featured filter bar excess before | 63 | 0 | 0 | 0 |
| Column and filter bar excess after | 0 | 0 | 0 | 0 |

Document overflow was zero even when the clear link left the column. The following clear link grew from 13.66 by 26 to 48 by 48. A 320 px viewport crop showed both wrapped chips and the control. Its accessible name is Makni sve filtre. One link in each scope group has aria-current. No tested filter link extended outside its column after the change. The category and tag text fragments previously intersected on all four featured samples. The new link boxes were disjoint on the featured sample and all five following cards per width.

Normal clear text fill changed from translucent red to #a51d35. Compositing the 3% black control over the 2% black bar on white gives about 2.75 to 1 before and 6.66 after. The 11 px category and tag links changed from 55% black to #514951 on the sampled white cards, about 4.76 to 8.67. The search tag stayed #6c757d on white, about 4.69. These measurements do not certify every premium gradient or hover state.

Desktop changes are deliberate. The filter values wrap beside a fixed clear control. Underlined category and tag links replace inline slash separators. Metadata, tag results and scope controls have a minimum height of 48 px, so some rows grow. Main and post widths and the 16 px scope font stayed unchanged.

## Navigation tests and limits

Four Django tests follow actual rendered links. They cover guest featured page two to a combined filter, reader all and following feeds with both filters through page two and clearing, an empty owner following feed after clearing, and a search tag with only a nonfeatured post. Feed and tag handling are tested with a literal plus sign. The tests isolate scheduled featured publication. Native keyboard and pointer checks remain separate.

Django check and migration dry run passed. All 315 Django tests passed in 89.507 seconds and all 12 Node tests passed. The test runner warned about the absent staticfiles collection directory. Local z/work/u01-filters-comparison.json contains selected measurements. The routes, node, final-check, final-migrations and final-suite logs share the u01-filters- prefix. Both QA server sessions were stopped, the temporary tabs closed and the viewport override reset.
