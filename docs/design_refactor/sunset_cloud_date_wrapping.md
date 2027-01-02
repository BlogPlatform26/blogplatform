# U05 post title and date wrapping on Zlatni horizont and Iznad oblaka

2027-01-02 against 13d577e. An enlarged inline year showed only the first two digits on a 320 px viewport. The year extended 73.56 and 71.56 px past the headers respectively. When sidebars returned at 768 px, even "Pozdrav" lost space. The title needed 94 and 86 px but had 17 and 0 px at scale 170. Even scale 100 left 51 and 54 px. Document width alone missed this problem.

Both themes now reuse the phone wrapping rules above scale 100. At 430 px and below the separators can disappear while every date part keeps its type size. From 576 px the title reserves up to 7rem before sharing a row, with the old combined margin and gap retained as column spacing. The date can move to another row. Unbroken titles can wrap anywhere. These changes apply intentionally to desktop where space runs out. All 60 short-title comparisons at 1440 px retained measured geometry. One unbroken cloud title previously exceeded its box by 958 px there.

## Paired browser evidence

A fresh in-memory copy from read-only .qa100e.sqlite3 provided synthetic Premium authors, guest list and detail pages and a December 19 post. The transaction rolled back before serving local GET snapshots. Fresh renders and a new server followed the template change. No submissions.

| Group | Views | Title too wide or collapsed | Header excess | Parts outside | Any local excess |
| --- | ---: | ---: | ---: | ---: | ---: |
| Short titles before | 440 | 50 | 92 | 62 | 122 |
| Long titles before | 48 | 32 | 40 | 12 | 40 |
| Additional list widths before | 84 | 18 | 4 | 2 | 18 |
| Focus and hover before | 20 | 4 | 6 | 6 | 8 |
| After in each group | Same | 0 | 0 | 0 | 0 |

Groups include repeated cases. Document excess and measured sibling intersections were zero on both sides. A collapsed title can paint beyond its own box despite zero intersections. Checks used over 1 px for local excess, escape and intersections, and under 1 px for collapsed titles. Inspected scrolled 320 px viewports and 768 px header crops on both designs, plus the 1440 px long cloud title crop.

- Short titles on both routes at height 900. All ten styles at 170 across widths 320, 360, 390, 430, 431, 575, 576, 768 and 1440. Also inline and corner at 100, custom inline at 120, gradient ribbon at 170 and duo split at 70 across 320, 390, 768 and 1440.
- Long titles repeated NaslovBezRazmaka six times. Both routes used classic vertical at 100 and inline at 170 across 320, 390, 576, 768, 992 and 1440.
- Additional list probes covered inline 100 and 170 and classic vertical 170 at 576, 767, 768, 820, 860, 900, 991, 992, 1024, 1100, 1200, 1280, 1366 and 1440. Reflow observed at 768 through 1024 in this set.
- Shift+Tab from the reaction button reached the author on both designs at inline 100 and 170 at 320, 390, 768 and 1440. All 16 stops plus four desktop hover states retained visible focus and a center hit on both sides.

Across 488 main pairs, 7,224 initial elements included 144 intentionally hidden slash separators. All other measured parts were present. Matched fonts, text or SVG fill, opacity, gradient and backing colors stayed equal, including the signature and actions. Geometry changed in 224 views. The extra widths had three transient like background differences during the existing 150 ms transition at 576 and 767. Direct final loads gave the same black backing on all three. No like styling changed.

Django targeted 26 and full suite 448 passed (270.974 s full). Node 44 passed. System check and migration dry run clean. Local z/work/wide-date-13d577e-* contains the three route manifests, fixture source, transcribed comparison totals and final logs. Other themes, backgrounds, user roles and physical devices remain outside this result.
