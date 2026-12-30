# Simple reader controls, editor headings and Retro profile

2026-12-30. Baseline 8dfda4d. U05 and U09.

The preview was applying raw post colors to article and comment headings and keeping old button colors on a new paper surface. It now reuses the reader CSS, applies published post ink to article headings and respects the separate body ink of custom comment areas. A custom article now gives its rich headings the same readable default title variable. Explicit title inks remain selected. Only in the preview, the like button changes foreground in the same frame as the paper.

Retro profile name, description, counts and author link now follow the paper. Focus uses a two-pixel outline. Simple bylines allow wrapping. Retro profile and Simple byline Premium names retain gradients and crowns on the sampled light and dark surfaces. Desktop colors and focus changes are intentional.

## Browser evidence

Compared 240 pairs at 320, 390, 768 and 1440 by 900. Each width had 12 blog lists, 12 details and 36 editor states. The frame used 320 on phones and 1360 on tablet and desktop. Tested Retro, Pattern and Image on factory paper, #14283b and explicit #345678 titles. Included Retro Premium paper and navy, long author names, plus gray #777777 with custom body ink. Eight editor sequences at each width set a manual title, reset it via visible Shift+Tab focus and Enter, then switched between paper and navy without saving.

- Byline overflow beyond the article fell from 24 cases to zero. The worst was 53.52 px on a 320 Retro Premium detail and list. Document and local scroll width alone missed the left edge. Final samples had no measured overflow or overlaps between the selected controls. Fonts and iframe widths stayed identical. Sampled box dimensions changed in 16 phone pairs at 320 and eight at 390, none at 768 and 1440.
- Preview versus equivalent list, comparing child fill, backing and opacity. Initial article heading differences fell from 16 to zero and comment heading differences from 36 to zero. All 32 resets and 32 paper switches matched the corresponding list on the sampled elements. All 32 manual title choices held. An intermediate build still had 11 like color differences during a 150 ms transition. Repeated all 144 editor states after removing the preview color transition. The final change touched only the editor and its Node test.
- On the 208 states outside the manual edit step, minimum calculated article heading contrast rose from 1.378 to 4.629, comments from 1.378 to 4.689 and likes from 2.388 to 4.689. Profile names on 168 solid samples rose from a minimum of 1.496 to 4.689. These figures use computed fills and opaque backgrounds with cumulative opacity. Premium gradients were checked for selected layers, without a raster minimum claim.
- Verified 40 Tab stops from avatar to name and author page link, plus eight Shift+Tab stops from like to byline. Inspected the 320 Premium navy viewport before and after, including scrolled focus, and the 390 scrolled standard navy profile. No forms submitted in the browser.

The Retro sidebar shares the custom paper. On navy at 390 the visible month and arrows used #5a5146, weekdays row #675e55 and archive link #5f5a52. The arrows had a translucent white backing. Check these controls on custom paper separately without repeating completed factory navigation.

Authenticated Django snapshots were rendered in memory, logged out and rolled back. Served locally with remapped preview, external scripts and form actions blocked. Restarted after edits. Closed the hidden tabs, reset viewport and stopped the server. 55 targeted tests, system check, migration dry run, 40 Node tests and 416 Django tests in 142.629 seconds passed. Existing staticfiles directory warning. Evidence in z/work includes simple-reader-{before,after,verified}.json, simple-reader-comparison.json (browser aggregates) and simple-reader-verified-{targeted,check,migrations,node,suite}.txt.
