# Rapid keyboard return from a wide table

2026-12-31, U06 and U05 against d61c530. Reused the [published box contents](published_box_formatting.md) including the nested long link, image and 650 px table in the right box. A signed-in synthetic reader viewed Retro lists and details, Simple Image lists and Polar lists at 320, 390, 768 and 1440 by 900 CSS px. In-memory Django snapshots, logout and rollback before serving GETs. The server restarted after template changes.

The first Tab, ArrowRight and Shift+Tab sequence positioned the reader at the link. A second rapid sequence starting from the focused link could leave smooth document scrolling heading to the table even after focus returned. Checked the settled position using consecutive scroll readings. At 320 on Retro the link stayed above the window even on later visual inspection. The root now uses automatic scrolling while a table region has visible keyboard focus. Confirmed smooth, auto, smooth on entry and return at 320. This behavior applies to desktop too.

| Width | Retro link top and bottom before | After |
| --- | --- | --- |
| 320 | -68 to -10 | 421 to 479 |
| 390 | -77 to -41 | 432 to 468 |
| 768 | -50 to 8 | 8 to 66 |
| 1440 | 10 to 46 | 10 to 46 |

Across 16 pairs, links outside or partly outside fell from 12 to zero. All final links had visible focus and a 2 px outline. Table offsets reached 80 px on both builds except Polar at 768 where they reached 16 of 17 px. Horizontal page movement stayed zero. All 128 samples retained text fill, background layers, opacity, font and box-relative rectangles. No document or box overflow, escaping link fragments or adjacent block overlaps. Link and cell contrast measured 15.039 on Retro and Image, 12.428 and 8.767 on Polar. Inspected scrolled 320 table and returned link and 390 returned link. No physical input claim.

## Featured title

On the guest featured page at d61c530 the browser pointer moved over a visible fragment of post 221 on each width. All four links changed from normal to hover with the [expected gradient stops](phase103d_home_title_gradient.md), transparent fill and text clipping on white. The existing card transform raised the title 6 px with unchanged width, height and font. No document excess. Inspected the 390 viewport. This resolves the [missing pointer observation](phase103h_gradient_visual_followup.md) for this title. Rendered pixel contrast remains open.

## Validation

47 targeted and 425 full Django tests in 240.172 seconds for the full suite, 42 Node tests, system check and migration dry run passed. Existing staticfiles warning. Hidden tabs closed, viewport reset and port 8017 verified free. Local z/work/table-d61c530-{baseline,focus,comparison}.json contains the fixture data and transcribed browser observations. Check and test logs use the same prefix.
