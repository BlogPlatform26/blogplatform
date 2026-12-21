# Reader links and Default Plus dates

On 2026-12-21 the comparison against e5b3931 found two separate faint dates in Default Plus. The comment time used partially transparent brown on a white card. The date beside the title used transparent text over a purple to bright yellow gradient and a faded yellow year.

## Reader actions

A synthetic reader with a 103-character username viewed an unliked detail and a liked list. Default, Dark, Classic, their Plus variants, Simple Pattern and Studio were measured at 320, 390, 768, 992, 1024 and 1440 px by 900 px. Across 96 pairs no document or sampled local overflow, action overlap with the name, time or text, or font change appeared. The lowest calculated contrast after compositing measured CSS layers was 4.576 for the ordinary author link, 5.129 for the time, 5.476 for the first comment word and 5.344 for the like label, its icon and the comments link. These are CSS measurements for the sampled states.

**Intentional desktop change.** At 992 px and wider with hover and a fine primary pointer, Comments and Open post gain 2 px above and below, using the existing flex gap. Comments grew from 21 to 25 px in all 48 desktop pairs. Like remained 25.33 px. All three kept 48 px on phones and at 768. In 18 more list pairs on Default Plus, Dark and Studio, row heights, label centers, widths, fills, icon fills and font sizes matched, including the wrapped Dark row at 992 and 1024. No intersections. All 36 sampled points 1 px inside the new top and bottom edges hit the links on desktop. Initial Classic phone probes were below the viewport. After Tab brought them into view both edges hit on both links at 320 and 390.

Default Plus list Tab at 1440 followed Unlike, Comments, Open, Edit, Delete and author. Both enlarged links retained the 2.67 px blue outline. Detail at 768 reached the composer. Inspected scrolled viewports at 768, Classic 320 and Default Plus 390. No posts, reactions or deletions submitted.

## Dates and customization

- Default Plus with factory body ink now shares Default's opaque #604f40 on white for comment times above 576 px. At 768, 992, 1024 and 1440 contrast rose from 2.842 to 7.807. A second same-minute comparison confirmed 9.498 unchanged at 320 and 390, 7.807 at 577 and an overlap of the two CSS media conditions at exactly 576 in this browser (inherited ink on white, 14.679). Tests check alternate body ink on both routes.
- Default Plus now shares the existing factory gradient correction on all widths. Changed primary, secondary, solid and duo settings are excluded by tests. Day and month retain their gradient with the secondary stop darkened from #ffd200 to #755600. On white, the year goes from 1.324 to 6.802 with full opacity. Both templates on list and detail at 320, 390, 576, 577, 768, 992 and 1440 yielded 28 pairs with matching fonts and rectangles, no title collision or measured overflow. Default calendar layout rules remain confined to Default.

The first pass sampled Edit and Delete during transitions and different minutes changed Classic timestamp widths by 0.53 px. An extra 11 pairs used the committed base template in memory against final HTML for the exact same fixture, on Default Plus detail and Classic list. Geometry matched within 0.001 px apart from the intended link hit area. No hover interaction or physical device claim.

## Verification

Django served GET snapshots in a hidden browser with a read-only synthetic database copied into memory, local mail and like autofocus for keyboard checks. Restarted after template changes. Clients logged out, transactions rolled back, tab closed, viewport reset and servers stopped. 13 targeted, 355 Django (148.996 seconds) and 19 Node tests passed. Django check and migration dry run clean. Existing warning about missing collected static files. Local z/work/u05-byline- files contain before, after and final render JSON, comparison JSON with transcribed DOM aggregates, and final-{targeted,check,migrations,node,suite}.txt.

At 390 the other sampled factory years also looked faint. Check Classic and Dark including Plus, Simple Pattern and Studio next. Custom combinations and pointer interactions remain open.
