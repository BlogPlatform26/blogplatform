# Magazin comment and article contrast

Compared against 5df5ba5. The customized article color previously reached the white edit field and translucent new field. The guest notice retained a translucent dark color over a dark article. The premium gradient switched to bright yellow even though the comment card still used #fffaf5.

Magazin now checks the article and white input surfaces independently. Plain article text, the comments heading, notices and the more link use the article ink. Comment inputs get opaque white, a readable border and text. Premium names keep the dark gradient on the fixed light comment card. These color changes intentionally include desktop. Saved preferences, explicitly formatted child colors, layout, date styles and action behavior were left alone.

## Browser evidence

Compared 60 pairs at 320, 390, 768 and 1440 px, each 900 px high. The signed blog and detail and guest blog used factory colors, dark blue with light ink, middle gray with gray ink, cream with white ink and dark blue with factory ink. A premium reader supplied a long unbroken word. The signed cases included both like states. The server rendered isolated GET snapshots from an in-memory copy of the synthetic database. The test client signed out and rolled back before serving. Restarted the server for the new template.

Minimum measured contrast includes composited alpha and computed text fill. The premium row uses the weakest sampled gradient stop.

| Sample | Before | After |
|---|---:|---:|
| Plain article and comment heading | 1.077 | 4.689 |
| Guest registration notice | 1.021 | 4.689 |
| New comment | 1.039 | 7.619 |
| New comment placeholder | 3.216 | 6.712 |
| Edit field | 1.108 | 7.765 |
| Premium name stops | 1.379 | 6.504 |
| Like, unlike and thumb | 8.015 | 8.015 |
| Comment word | 7.486 | 7.486 |
| Timestamp | 5.776 | 5.776 |
| Submit | 5.169 | 5.169 |

No measured change to text sizes or element widths and heights. All twelve factory resting samples matched. No document excess, sampled local excess above one pixel or control intersections. Checked article, action bar, comment section, card, header, form and fields.

On both signed routes with factory and dark blue/light ink, Enter on Edit focused the editor. Tab reached Save then Cancel. Enter returned to Edit. Shift+Tab from Submit reached the new field. All 80 final focus samples matched focus-visible and passed center hit testing after scrolling. Seventeen initial immediate samples missed the center before the change. Ten final samples needed a repeated read while scrolling. This records settled behavior only. Inspected the scrolled 390 by 900 viewport with the edit field focused. No submit, deletion or like mutation.

The desktop edit and delete icons start at opacity zero until interaction. Their resting state is excluded from the visible contrast results. Remaining work includes settled hover and focus colors, restricted and expanded lists, embedded content and physical touch. No claim for other designs or delivery to production.

## Validation

39 targeted tests, 393 Django tests in 159.174 s and 31 Node tests passed. Django check and migration dry run clean. Existing missing collected staticfiles warning. Browser closed, viewport reset and port 8017 free. Local z/work/mag-reader-before.json and mag-reader-after.json contain fixture palettes. mag-reader-comparison.json contains transcribed browser aggregates. Test logs use the same prefix with targeted, check, migrations, node and suite suffixes.
