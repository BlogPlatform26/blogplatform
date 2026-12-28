# Dense weeks in Dark, Classic and Simple Retro

2026-12-28. A full linked week exposed two separate mobile defects. Dark and Classic expanded the document and labelled dates under the wrong weekday. Simple Retro kept the document inside the screen but assigned overlapping click areas to adjacent links.

## Change and scope

Weekdays and dates now share one labelled horizontal scroll region with an inset focus outline. At widths through 991.98 px and on devices reporting any coarse pointer, seven 44 px tracks with six 6 px gaps need 344 px. An instruction appears only when the container is narrower. The selected day no longer scales into the edge on these screens. Both month arrows and all linked dates have a minimum side of 44 px. On wide touch or hybrid devices this deliberately changes the desktop calendar height and enables local scrolling. Ordinary desktop keeps its earlier dimensions. The named region and focus outlines are intentional keyboard changes at all widths.

## Browser evidence

Guest blog and canonical article on each design with posts on 21-28 December and the 28th marked today. Rendered with an in-memory copy of the isolated QA database, synthetic users, no media or network mail, rolled back before serving. Compared templates at 742ffa3 and the edited templates at fixed 320, 390, 768, 991, 992, 1024 and 1440 px widths, height 900. Fixed-width navigation avoids measuring Retro's 180 ms transition during a resize.

| Measurement in CSS pixels | Dark and Classic before | Retro before | All three after |
| --- | --- | --- | --- |
| Document excess at 320 / 390 | 78 / 74 | 0 / 0 | 0 / 0 |
| Card / grid excess through 991 | 99 / 113 | 9 / 9 | 0 / 0 |
| Maximum weekday center error through 991 | 107.82 | 0 | 0 |
| Intersecting linked date pairs through 991 | 0 | 6 | 0 |

All 42 pairs ended with zero document, card, title and grid overflow and no linked date collisions. Local scrolling intentionally retains 113-117 px inside the named region on the smaller widths. At 992, 1024 and 1440 the calendar box, grid, eight links and both arrows retained all rectangle coordinates and sizes. The existing 2.58 px maximum weekday center difference on Dark and Classic remains on fine desktop. The shortest linked date side is still 27.8 px there and 26 px on Retro.

In 18 additional renders at the three larger widths only the coarse pointer predicate was forced true on the served test copies. Minimum side 44 px, aligned headings, zero document, card or grid overflow and no date collisions. This simulation does not establish physical touch behavior.

Actual text fill, backing layers, font family, size and weight of the linked 21st, today, first weekday and both month arrows matched in the 42 pairs. Calculated ratios include the arrows' white layer at 26% over the local base.

| Design | Day | Today | Weekday | Arrows | New 14 px hint |
| --- | --- | --- | --- | --- | --- |
| Dark | 10.838 | 5.342 | 8.128 | 8.207 | 11.758 |
| Classic | 7.966 | 5.782 | 6.783 | 17.613 | 8.569 |
| Simple Retro | 5.098 | 6.297 | 6.076 | 7.532 | 8.569 |

At 320, 390, 768 and 1440, Tab from 26 reached 27, Enter opened its canonical article, Back restored visible focus to 27 and Tab reached 28 with scrollLeft zero. All 12 paths hit the correct element at both returned and onward centers. Inspected scrolled viewports for Dark at 320 and Classic and Retro at 390. On Retro, allow the page to finish scrolling to the sidebar below the posts.

## Verification

32 targeted and 391 full Django tests passed (158.853 s full), along with 26 Node tests, system check and migration dry run. Existing missing collected staticfiles warning. QA servers stopped, hidden tabs closed and viewport reset. Local z/work/dense-days-{before,final}.json contain route manifests, dense-days-measurements.json the grouped browser observations and dense-days-{targeted,check,migrations,node,suite}.txt the checks.

Keep other designs, custom surfaces, hover and press, physical touch, embedded content and outstanding journey cases open. No account behavior changed.
