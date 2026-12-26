# U05 comments and likes on custom content backgrounds

On Simple Pattern, Simple Image, Simple Retro and Studio (soho), the link colors were fixed even when the author darkened the post. Fields and comment cards added a translucent tint, making light text hard to read. The restriction notice nearly disappeared.

The template now checks the saved content color against the corresponding factory setting. On changed backgrounds it uses that solid color locally and keeps readable body and accent colors. If a body color falls below 4.5 to 1, the more legible of black and white replaces it in the reader controls. A failing accent uses the resulting text color. The change intentionally extends to desktop colors, field borders and focus outlines. It does not update stored preferences or post content.

## Paired browser evidence

The isolated QA server rendered the base template at 1189cb5 and the current working tree from the same synthetic posts. A read-only backup of the QA database ran in memory. Django clients logged out, transactions rolled back and the local snapshot server allowed only GET. The browser compared the first matching post in each fixture at 320, 390, 768 and 1440 CSS px, height 900.

| Background | Fixture | Pairs | Example minimum before | After |
| --- | --- | ---: | --- | --- |
| #14283b | Detail without a like and list with a like | 32 | Like label and thumb 2.388, comment author 1.128 | 13.571 |
| #14283b | Restricted detail | 16 | Static like count and notice 1.021 | 13.571 |
| #777777 | Detail with original body ink | 16 | Heading 1.005, first word 1.562 | 4.689 |
| #fff6df | Detail with #264563 text | 16 | Heading 3.017 | 9.225 |
| Factory | Detail | 16 | Comment author 4.858 | 4.858 |

Measurements used child text fill, icon pseudo-elements, opacity and composited CSS backgrounds. The first correction left eight phone samples at 4.087 on gray because the card still applied an 8% foreground tint. The final selector covers the modern card. The sampled headings, bylines, action labels, views, icons, comment author, time, first word, new field, placeholder, submit and restriction states now meet 4.5 to 1. No measured document or local horizontal excess, control or text intersections, font-size or rounded width and height changes. The factory samples retained their measured colors.

On all 16 dark detail fixtures, Tab from Comments reached Edit. Enter opened the text field, Tab reached Save and Cancel, then Enter returned focus to Edit. All five steps showed keyboard focus before and after. Field text improved from 1.108 to 13.571. The final new-field border matched #ecf4ff on #14283b. Inspected crops of the 390 Simple Pattern and 1440 Studio viewports. No browser submissions. Reset the viewport, closed the hidden tab and stopped the server.

Eleven focused tests, 366 Django tests in 108.177 seconds and 20 Node tests passed. Check and migration dry run clean. Existing missing collected staticfiles directory warning. The factory test sets explicit defaults to avoid legacy palettes inherited by a test user ID. Local evidence under z/work includes u05-background-server.json, u05-background-comparison.json (transcribed browser aggregates) and u05-background-{targeted,check,migrations,node,suite}.txt.

Only these saved content backgrounds and fixtures are covered. Live editing, other designs, factory backgrounds with custom text alone, pointer states and the remaining journeys stay open.
