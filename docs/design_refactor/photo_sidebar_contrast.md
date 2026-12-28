# Photo sidebars and long user boxes

2026-12-28 against 65884ad. The same 81-character unbroken box title expanded the page in all seven special designs. A second fixture included 120 unbroken body characters and an existing follow. At 320 px the factory blog exceeded its viewport by 223–225 px with just the title and by 603–703 px with the long body too. The defect also affected desktop.

## Comparison

An authenticated synthetic reader viewed Nebeska klasika, Ponocna elegancija, Ruzicasti vrt, Stara aleja, Staza prema vrhovima, Jedro u suton and Misticno jezero. Each had an empty archive, populated blog, post detail, two 23 px Verdana custom heading colors (#193b50 and #ffedbd), and the following fixture. The hidden browser measured each at 320, 390, 768 and 1440 by 900 CSS px. Django rendered GET responses from the synthetic database in memory with logout and rollback. The local replay removed CSRF inputs and blocked submissions.

| Width | Pages with horizontal excess before | After |
| --- | ---: | ---: |
| 320 | 42 | 0 |
| 390 | 42 | 0 |
| 768 | 21 | 0 |
| 1440 | 36 | 0 |

All 168 pairs retained the measured fonts. Local excess reached 730 px in titles and 760 px in body text before. It is now zero, including the second box. Headings did not overlap the next block. Only the 21 previously expanded tablet views changed sampled x positions or widths. For example, the custom Nebeska archive heading narrowed from 946.86 to 634.67 px. On desktop long text intentionally wraps and pushes subsequent content down. Measured horizontal geometry stayed fixed.

## Readability and controls

Five themes extend their existing calendar backing to cards with headings. Jedro gets an opaque surface behind user content and the empty archive. Sidebar headings keep their configured ink, using a contrasting backing when needed. The earlier calendar ink rules remain on the five themes. These color and focus changes also apply on desktop. Previously translucent photographic layers without a stable backing are not assigned a baseline ratio.

- Computed text fill and CSS backing layers, including secondary label opacity, gave a minimum of 6.85 for archive headings, 6.474 for archive entries including empty text and 4.748 across all sampled labels. The Ruzicasti profile blog name changed from 4.229 to 6.853. Follow text changed from 4.089 to 7.392 on Nebeska and 3.332 to 6.551 on Ruzicasti.
- At each width and in each follow state, Tab from the author name reached the follow control and then more options. Tab from the linked day reached the archive. All 56 paired paths preserved targets and heights. Focus was visible with a solid outline at each stop. The archive ring is inset. Inspected scrolled 390 px viewports for Stara aleja and Jedro. No follow, block or restriction was submitted.
- This covers plain user box text, not arbitrary embedded content. Other pointer, touch, palette and desktop target cases remain separate. The U08 settings route still only serves deletion information via GET. Creating a deletion request would change account behavior.

Local z/work/photo-side-before.json and photo-side-after.json contain fixture manifests. See photo-side-measurements.json for browser measurements, and photo-side-{targeted,check,migrations,node,suite}.txt for checks. Both browser overrides were reset, tabs closed and servers stopped.

Django check and migration dry run passed. All 27 targeted cases, 390 full Django tests in 109.883 seconds and 26 Node tests passed. The existing missing collected staticfiles warning remains.
