# Short posts on photographic backgrounds

2027-01-02, U05 against 2ec91bd. A one-word article places the action row and empty comments higher on the photo than the longer article fixtures. On Zlatni horizont at 1920 x 900, one of 11 source photo samples under the guest button gave an estimated 2.837 contrast at (955, 671) after the gradient. This is a source image estimate subject to raster filtering. The new solid #251a13 under #ffd5ac yields 12.433 for the button and thumb at the same location.

## Browser comparison

The hidden browser loaded 96 Django GET snapshots at each of 320, 390, 768, 1440 and 1920 x 900 before and after the change. The same synthetic data was rendered in memory for list and detail, factory and saved (#182033 paper, #eef4ff ink), guest, restricted reader and signed-in reader who already liked the post. Each post had one like and no comments. No form submissions were enabled.

Across 480 pairs, 2,960 text and icon samples plus 480 row boxes, there was no document or local horizontal excess or adjacent overlap beyond 1 px. The actual text fill, pseudo-element ink and ancestor backgrounds were inspected. The numbers of samples without a solid layer above the photo were 0, 0, 74, 348 and 348 by width before and zero afterwards. Exposure counts identify risk. They do not measure failed contrast. The minimum settled ratio was 4.536 across widths.

| Design | Actions and icons, 768+ | Comment heading | Empty or guidance |
|---|---:|---:|---:|
| Vodopad u magli | 7.707 | 7.107 | 6.446 |
| Planine u magli | 6.953 | 4.627 | 6.486 |
| Nebeski mir | 6.662 | 4.589 | 6.781 |
| Zlatni horizont | 12.433 | 14.144 | 12.433 |
| Iznad oblaka | 8.19 | 8.19 | 6.596 |
| Šumska svjetlost | 9.042 | 6.341 | 6.589 |
| Zlatno polje | 11.808 | 11.808 | 11.808 |
| Polje lavande | 9.576 | 10.361 | 9.576 |

Intentional tablet and desktop changes start at 768 px. The first four designs get local action backgrounds. Factory comment headings get local backgrounds on the first four and Šumska svjetlost. The first six get backgrounds for empty states and guidance. The last two controls retained their paint. Across all pairs 528 text boxes narrowed to fit their content. Button and link widths, positions, heights, fonts, line heights and foregrounds were preserved. Active controls were at least 48 px high through 768.

Crossing to tablet width applies the button surface immediately. Shrinking rapidly from 1920 to phone width produced 46 transient background differences as the button faded to transparent below the photograph. All 64 fresh phone loads at 320 and 390 matched the original geometry and background chain for the four affected action themes, both routes and palettes, guest and signed reader.

Tab from the author through available reactions, comments and open links covered four factory lists at 1440 and three Zlatni detail roles at 768. All 17 paired stops matched focus-visible and passed center hit checks. Restricted static counts were skipped. Final minimum focused text contrast was 6.662 and the minimum on 12 hovered focused actions was 7.707.

## Zlatni horizont

The factory calendar now has an opaque surface at every width. Factory solid date and author backgrounds change from 768 px, including full year opacity. Guest factory, guest saved and signed factory list/detail pairs at 320, 390, 575, 767, 768, 992, 1440 and 1920 yielded 48 pairs and 624 rectangles with unchanged geometry, fonts and ink, no local excess or overlap. At 768+ the month title reached 13.580, arrows 13.347, weekdays 5.744, regular and linked dates 13.600, today 11.797, classic vertical date 11.693 and author 13.256. Narrow calendar samples also cleared 4.5.

Both arrows and linked December 19 passed nine keyboard focus and center hit checks at 390, 768 and 1440. The white focus outline on 19 was visible in the scrolled 390 viewport. At 1440 three hover checks on focused links reached at least 12.318. Four additional guest renders at 1920 confirmed that custom date ink, a gradient date effect, custom box title and custom post title bypass the corresponding factory rules. Arbitrary custom combinations remain unverified.

## Reproduction and limits

Local work artifacts use the short-2ec91bd- prefix. sBefore.json and sFinal.json contain identical route manifests. fixtures.py records the render harness, glare.json the source samples and comparison.json the transcribed browser aggregates. The intermediate sAfter build was superseded. The final-* logs cover 23 targeted tests, system check, migration dry run, 44 Node tests and all 446 Django tests in 227.292 s for the Django suite. All passed. Check the Zlatni horizont profile name and statistics over the bright sunset separately. Retain the other open journey and design gates.
