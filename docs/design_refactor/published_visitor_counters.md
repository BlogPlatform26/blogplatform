# Published visitor counters

2027-01-01 against 5b83264. U05 and U08. The [settings check](visitor_widget_choices.md) established placement selection. On the blog, blog/analytics.py maps page types to Blog naslovnica and Detalj posta with Druga stranica as the fallback. No post title enters this list.

## Browser evidence

Guest blog snapshots used a synthetic owner and in-memory database copy. A fixed summary supplied counts with tracking, map and geolocation off. Fresh renders after edits. The embedded browser requested 320, 390, 768 and 1440 by 900 CSS px. No interactive elements occurred inside these widgets. No consent prompt or live activity was generated.

- Default had 12 placement comparisons. Small upper left and large lower right widgets stayed 260 px wide. The large full-width widget measured 296, 366, 696 and 1296 px. The small example used 9, 11 and 90. Other examples used 1234, 1236 and 12340, with 1231, 2 and 1 in the page list.
- The large lower right comparison covered Iznad oblaka, Planine u magli, Šumska svjetlost, Vodopad u magli, Nebeski mir, Dark, Dark Plus, Nebeska klasika and Asfaltni plamen. A tenth template, nebesko_polje, is outside the catalog and excluded from the 37. The following 40 pairs include its four widths.
- Before the repair, 12340 split across lines in 15 views (12 catalog cases). Iznad oblaka at 768 used five lines. Its page count 1231 also split, as did the legacy template's. Nebeska klasika at 1440 had 6 px of local excess. No document overflow or adjacent sibling overlap above 1 px. The second pass caught the split page count visually despite a clean overflow measurement.
- Afterward all tested numbers occupy one line. No sampled horizontal excess or sibling overlap. All 1120 paired elements retained text, font family, size and weight. All 40 widget widths and x positions matched. Of 414 changed rectangles, some result from the next rows moving up. Fifteen widgets became shorter. At 1440 the five light photo widgets intentionally lost 19.25 px of height and the narrow Nebeska klasika counter gained space inside its original column.
- The stats container now uses its available width. At 233 px or less the large size reduces gaps and horizontal padding. At 202 px or less each card gets its own row. Page labels can wrap while the count keeps its width. Inspected document crops of 320, 768 and 1440 layouts including the 154.02 px tablet widget.

## Color and scope

The five factory photo themes now put a solid local background under the widget content and reuse their value ink for labels and section headings. This includes desktop. Computed text fill and backing layers gave the following contrast ratios after compositing translucent card and row colors. No ratios are inferred from the old photographic backing.

| Theme | Active pages heading | Stat label and value | Page row | Note |
| --- | ---: | ---: | ---: | ---: |
| Iznad oblaka | 6.863 | 7.047 | 5.637 | 6.596 |
| Planine u magli | 5.901 | 6.164 | 5.288 | 6.452 |
| Šumska svjetlost | 5.498 | 5.854 | 5.070 | 6.128 |
| Vodopad u magli | 9.296 | 9.860 | 7.799 | 6.340 |
| Nebeski mir | 13.371 | 14.346 | 10.082 | 6.452 |

Dark and Dark Plus notes went from 1.154 to 11.758 on #111. Nebeska klasika labels went from 4.493 to 7.844 on #fafafa. The photo override requires the original box title and background. A saved #14283b heading on Iznad oblaka retained that fill at all four widths. The first test inherited a legacy title color. The corrected test sets the factory pair explicitly before saving a custom color.

## Checks and boundaries

Django system and migration checks passed. All 19 targeted tests and all 429 Django tests passed (155.251 s full run), along with 42 Node tests. The existing missing staticfiles directory warning remains. Local evidence in z/work uses counters-5b83264- with before, themes, extras, after and final route manifests, comparison.json (transcribed browser aggregates), targeted2, check, migrations, node and suite logs. The earlier targeted log records the fixture mismatch.

Live refresh, map and owner link states, other palettes, physical input and larger counts are outside this sample. The full catalog and U01–U12 remain open.
