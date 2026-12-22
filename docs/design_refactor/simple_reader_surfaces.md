# Profile and page navigation on Simple backgrounds

2026-12-22 against 1422aed. In the 390 px Image list the page number, Next link, profile name and follower counts were drawn directly on the bookshelf. The body color behind the photograph cannot establish the contrast. The same issue could affect the empty blog notice.

## Change and scope

Simple Image and Simple Pattern now use an opaque box under the profile, pagination and empty post list when the body and box colors match the defaults. The selected box border is retained. A regression test covers both routes, changed body and box colors separately and exclusion of Simple Retro.

**Intentional desktop changes** include the panel and page navigation backgrounds, padding, increased link height and focus outline. The Image panel grew from 101.97 to 127.30 px at 1440 and 101.97 to 165.61 at 992 where the long name takes a third line. Panel width and sampled desktop calendar rectangles stayed fixed. The empty notice grew from 24 to 49.33 px. Below desktop, taller page navigation or notices can push the calendar down.

## Browser evidence

Hidden browser with 900 px viewport height at 320, 390, 768, 992 and 1440. Paired 40 signed-in views covering detail, first and second list pages and an empty blog in each design. Synthetic data, read-only browser responses and test client logout. No sampled document or local horizontal excess, component collisions, font or opacity changes. Post heading measurements matched. Inspected the initial 320 px empty view and scrolled 390 px Image viewports.

- Name, counts, page label and empty text use #57534e on #fffefb for 7.564 to 1. The link uses #3d6274 on that surface for 6.512 to 1. All 20 links grew from 30.33 to 48 px.
- An intermediate draft let Bootstrap set a gray focus background with only 1.400 to 1. The final focus state has white text on #3d6274 for 6.567 to 1 and a 2 px #244659 outline. Shift+Tab from the previous-month control reached Next on Image 390 and 1440 and Pattern 768, and Previous on Pattern 320 and Image 390. Shift+Tab from Follow reached the profile name on Image 390 and 1440. No subscription changes or form submissions.
- Pointer states, custom combinations and live editor updates remain outside this evidence. List pages were rendered separately without activating the page links.

Local z/work/simple-reader-surfaces-comparison.json and simple-surfaces-final-*.txt. Three targeted tests, 359 Django tests in 115.309 s and 19 Node tests passed. Django check and migration dry run clean.
