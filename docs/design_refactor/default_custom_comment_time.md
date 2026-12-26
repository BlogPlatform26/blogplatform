# Default comment times with custom text colors

2026-12-26 against 816e924. On the list and detail pages the Default timestamp rule applied unconditionally, while Default Plus only received it with the original body color. Changing the body color on Plus exposed #8a7a6a at 78% opacity on white, even for a dark selected color. The resulting 2.842 contrast affected a 14.72 px timestamp.

## Change and scope

Both layouts use the same local rule above the phone breakpoint. The original #2f241c body setting keeps the #604f40 timestamp. Other valid six-digit settings supply the timestamp color when their sRGB contrast on white reaches 4.5. Lighter choices use #1f2937 there. The saved preference, post body, mobile card tint, date gradient and layout are unchanged. The tablet and desktop color change for custom settings is intentional.

| Body setting | Default before | Default Plus before | Both after |
| --- | ---: | ---: | ---: |
| Factory #2f241c | 7.807 | 7.807 | 7.807 |
| Custom #284860 | 7.807 | 2.842 | 9.606 |
| Light #dadada | 7.807 | 2.842 | 14.679 |

Values cover 768 and 1440 px. At 320 and 390 both kept 9.498 using inherited ink at 90% opacity over the 8% card tint on white. Extra blue detail pairs at 577 matched the wider rule. At exactly 576 this browser matched both media conditions. Phone ink remained inherited and Plus gained the opaque white backing and full opacity already used by Default at this boundary.

## Evidence

- The hidden browser compared 48 pairs across the four widths, two themes, three settings and two routes plus four boundary pairs. Height 900 CSS px. One reader had liked the list post and had not liked the detail snapshot. A memory copy of the isolated QA database held the test preferences. The server restarted after template edits, rendered the old base template from Git and current template with the same comment, and served GET previews only. Clients logged out and fixtures rolled back.
- Each pair included time, author, first comment word, Like or Unlike, Comments, field, Submit, card body, header and actions. All 520 rectangles and font properties matched after eight pairs were checked again at fixed widths. Earlier resize samples captured the action group's transition, including a 0.032 px shift and up to 3 px during a breakpoint switch. No measured document or local horizontal excess or intersections among the six tested pairs of neighboring elements. Only timestamp fill (18 pairs) and backing or opacity (10 pairs) changed. Like and Comments labels and icon pseudo-elements kept #7a2cff and the first word kept #111827.
- Inspected Plus list crops at 768 and the scrolled 390 viewport. On the blue Plus detail at 390, Tab from Comments reached Edit. Enter opened the field, Tab reached Save then Cancel, and Enter returned focus to Edit. All five focus observations showed a 2.67 px #163b76 outline. No submissions. The viewport was reset, tab closed and server stopped.
- Nine focused tests, 364 Django tests in 152.984 seconds and 20 Node tests passed. Django check and migration dry run clean. The test runner warned about the missing collected staticfiles directory. Local evidence in z/work uses u05-custom-default-server.json, u05-custom-default-comparison.json (transcribed browser aggregates) and u05-custom-default-{targeted,check,migrations,node,suite}.txt.

This checks saved palettes on rendered pages. Live editor preview, author-selected backgrounds on other themes, physical devices and other journey states remain separate.
