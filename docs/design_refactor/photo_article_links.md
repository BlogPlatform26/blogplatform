# Article links across the remaining photographic designs

2026-12-31. U05 and U07 compared with 14748d4. The [earlier baseline](article_link_baseline.md) already included Svemirski horizont, Zlatno polje, Čarobni sumrak and Kraljevska pozornica. It did not establish the keyboard and pointer states of the linked heading. This pass used the same long article as the [dark article check](dark_photo_articles.md) with a signed-in synthetic reader.

## Initial check

On the list at 320 × 900 the ordinary link and long list link had the same ratio. The nine unchanged designs were Svemirski horizont 14.278, Zlatno polje 6.639, Čarobni sumrak 11.566, Kraljevska pozornica 12.541, Dimni akordi 10.993, Jedro u suton 7.586, Sjene ulice 8.611, Mjesečev ples 10.821 and Asfaltni plamen 11.784. No measured document or article overflow, escaped links or overlap of adjacent article blocks on any of the 14 lists. At 390 × 900 all 28 paragraph and heading links received keyboard focus and hover. These nine have only this narrower evidence from this run.

## Five factory changes

Litica and Podvodna had readable resting blue links but darkened to #0a58ca on hover. Both keep their original backgrounds. The three translucent themes now use their own comment field backgrounds behind the article, extending 6 px to support focus outlines. Photographs outside the reading area remain. Color and backing changes intentionally apply to desktop too. Stored body or background overrides disable the new treatment.

| Design | Rest at 320 before | Hover at 390 before | Final fill on backing | Final ordinary link at rest and on hover |
| --- | ---: | ---: | --- | ---: |
| Litica u noći | 4.666 | 3.262 | #a9d2ff on #000000 | 13.350 |
| Podvodna tišina | 4.506 | 3.150 | #9edfff on #010611 | 13.958 |
| Nebeska klasika | image | image | #66452d on #f8f5ee | 7.859 |
| Ružičasti vrt | image | image | #7a2847 on #fff1f4 | 8.614 |
| Stara aleja | image | image | #ffcd92 on #251d18 | 11.360 |

The original photo layers have no single measured baseline ratio. Computed child fill and backing gave minimum 7.859 for linked bold headings and long list links, 6.223 for paragraph text, 8.230 for quoted sources and 12.018 for explicitly styled editor text.

Compared lists, details and details with injected custom preferences at 320, 390, 768 and 1440 × 900 CSS px. In 60 pairs all 780 font and article-relative rectangle samples matched. No change in main titles, quotes, manual spans or any of the 20 custom cases. No document or sampled local excess, escaping links or adjacent block overlaps. Custom cases check preservation only.

Shift+Tab from the heading reached the paragraph link. Tab then traversed the heading, quoted source and long list link. Moving the pointer to each focused link on the 20 factory lists produced 80 visible focus and hover states, 2 px outlines and underlines, and no horizontal page movement. Inspected scrolled Stara aleja and Podvodna tišina at 390 and Ružičasti vrt at 320. Links were not activated. No physical input or pixel sampling claim.

## Validation

Django rendered GET snapshots in memory from isolated QA data. Sessions logged out and transactions rolled back before serving. Restarted the server after template edits, closed hidden tabs, reset the viewport and verified port 8017 free. 52 targeted tests, 424 Django tests in 187.377 seconds and 42 Node tests passed. System check and migration dry run clean. Existing missing collected staticfiles warning. Local z/work/links-14748d4-{before,after,comparison}.json holds fixture definitions, transcribed observations and aggregates. Logs use the same prefix.
