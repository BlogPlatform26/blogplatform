# Guests and restricted readers on eight scenic designs

2027-01-02, U05 at 759771b. No application or desktop changes.

## What readers saw

Each post had one like from the subsequently restricted reader and four comments including an 85-character word. All 32 guest responses had the registration message and a Like button. All 32 restricted responses showed a restriction notice and a static count with the already-liked label. Neither role saw a composer. Both saw the same counts. No likes or comments were submitted.

The browser covered list and detail pages with factory settings and saved article colors (#182033 and #eef4ff), both roles, and 320, 390, 768 and 1440 px widths at 900 px height. Across 256 views there was no measured document or local horizontal overflow and no intersection exceeding 1 px between sampled controls, notices, counts or headings. Active targets were at least 48 px high through 768 and at least 25 px high at 1440. Like text was 14 or 16 px, links and notices 14 px and discussion headings 24 px.

## Contrast and photo boundary

Minimum ratios use computed text and icon fills over composited ancestor colors. Actions include the count, comments, open link and views. The final four columns show whole pixels from the bottom of the absolute body photo on the factory guest list to the earliest measured row or child across the fixtures. These samples sit below the photo. Shorter posts can place controls over a different background.

| Design | Actions | Heading | Notice | 320 | 390 | 768 | 1440 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Vodopad u magli | 7.684 | 7.085 | 6.435 | 1128 | 1052 | 513 | 29 |
| Planine u magli | 7.171 | 4.772 | 6.599 | 1167 | 1091 | 556 | 41 |
| Nebeski mir | 6.585 | 4.536 | 6.738 | 1149 | 1072 | 523 | 66 |
| Zlatni horizont | 15.365 | 17.479 | 15.365 | 1222 | 1121 | 152 | 129 |
| Iznad oblaka | 8.19 | 8.19 | 6.459 | 1112 | 1036 | 103 | 55 |
| Šumska svjetlost | 9.042 | 4.959 | 5.728 | 1114 | 1038 | 513 | 55 |
| Zlatno polje | 11.808 | 11.808 | 11.808 | 1125 | 1049 | 548 | 65 |
| Polje lavande | 9.576 | 10.361 | 9.576 | 1137 | 1061 | 560 | 29 |

## Keyboard and pointer

Tab from the author link reached Like for guests and skipped the static count for restricted readers. Both reached Comments and, on lists, Open post. All 40 factory list stops at 1440 and 24 saved detail stops at 390 matched focus-visible and passed center hit testing. Minimum foreground ratio was 6.585. The 40 desktop pointer checks with keyboard focus retained had a minimum of 9.558. Inspected scrolled viewports on Planine at 1440 and on Zlatni horizont and Polje lavande at 390. The dark Zlatni horizont sample had a white outer ring around the blue focus outline.

Used GET snapshots from an in-memory backup of the isolated QA database. Logged out and rolled back before serving, then stopped the local server, closed the hidden tab and reset the viewport. Local evidence under z/work includes roles-759771b-fixtures.py, roles-759771b-roleBefore.json and roles-759771b-comparison.json (transcribed browser aggregates). No test suite rerun for documentation alone.
