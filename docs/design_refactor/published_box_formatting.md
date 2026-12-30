# Published formatted boxes and Polar headings

2026-12-30 to 31. U06 and U05, compared with 657d35a.

## Scope

The QA owner added two boxes and edited the right one through Django. A separate signed-in reader viewed real list and detail responses through a local read-only snapshot server. The synthetic SQLite copy stayed in memory. Users signed out and the transaction rolled back. Fixtures used default, dark_right, simple_image, simple_retro, planine_u_magli, polarna_svjetlost, magazin, soho, jedro_u_suton, misticno_jezero and stara_aleja. Simple Image box and Retro content used navy #14283b. Other surfaces used defaults.

Each box had a centered long heading, a quote, nested lists with a 72-character link and a 40 px indented paragraph with 24 px text. Right boxes also had a square static image, 650 px table and code. These are sanitized form inputs. Toolbar insertion of every element was outside this check.

## Paired browser results

Each viewport was 900 CSS px tall. Each row represents 22 pages and 44 boxes. All final page and local excesses, escaping links and measured block intersections were zero.

| Width | Pages too wide before | Maximum page excess in px before | Boxes too wide before | Links outside before | Scrollable tables both builds |
| --- | --- | --- | --- | --- | --- |
| 320 | 8 | 460 | 24 | 24 | 22 |
| 390 | 8 | 390 | 24 | 24 | 22 |
| 768 | 6 | 450 | 24 | 8 | 14 |
| 992 | 6 | 501 | 24 | 24 | 22 |
| 1440 | 6 | 418 | 24 | 24 | 22 |

The largest local excess fell from 568 px to zero. All 110 images retained their proportions. Eight tables fit at 768. All 1,870 paired font samples retained size, weight, line height and family. Caption, content, image and table wrapper widths stayed fixed. Long text wrapping, box heights, quote and link colors, reading surfaces and keyboard outlines intentionally change on desktop too.

Actual text fill against computed background layers, including opacity and sRGB composition, gave minimum ratios of 5.099 for content, 7.144 for quotes and 5.075 for links. Before the fix 120 of 220 links fell below 4.5 in this calculation. None did afterwards. The 200 measured captions reached at least 6.981. These are CSS measurements only. The 20 Simple Image gradient captions need separate pixel evidence. Planine and Polar use solid box reading surfaces. Rendered tests retain custom title overrides.

Polar's factory article h4 contrast rose from 1.026 to 12.980 across ten list and detail pairs. The main post title retained its fill, backing, font and bounds. The change is scoped to the article interior and the factory title setting.

## Keyboard and limits

On the list pages of Retro, Polar and Magazin, Tab reached the wide table from the nested link. Right Arrow scrolled the table 16 to 40 px with zero horizontal page movement. Shift+Tab returned to the link with a 2 px outline in all 14 cases. Magazin at 768 had a fitting table. The new 8 px scroll margin protects the outline near the top edge. A rapid locator sequence on Retro at 320 left the focused link above the viewport. Ordinary tab-scoped key navigation returned it visibly at y 421 to 479. Keep rapid movement during smooth scrolling open. Visually inspected scrolled phone viewports at 320 and 390. Physical input remains separate.

## Evidence

Local z/work contains published-boxes-before.json and published-boxes-focus.json for saved fixtures, published-boxes-comparison.json for browser aggregates and published-boxes-focus-{targeted,check,migrations,node,suite}.txt for checks. Passed 48 targeted Django tests, 420 full Django tests in 189.019 seconds, 42 Node tests, system check and migration dry run. The existing missing staticfiles directory warning remains. QA tabs closed, viewport reset and server stopped.
