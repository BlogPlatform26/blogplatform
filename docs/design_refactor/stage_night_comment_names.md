# U05 Premium comment names and mentions on nine designs

2027-01-01 against d28e45a. [Stage fields](photo_comment_fields_and_likes.md), [night fields](night_comment_fields.md) and [inline editing](inline_comment_card_width.md) covered entry and editing. Published comments still used the same purple through gold Premium gradient on pale and dark surfaces. Five designs also used purple for underlined mentions on dark cards.

## Changes on phones, tablets and desktop

The existing light Premium gradient now appears on eight dark comment cards. Polarna uses the dark gradient on its pale card. Crown fills changed in eight designs. Mjesečev retained its existing SVG fill. The five weak mentions inherit the comment text color and keep their underline. Article preferences, stored text, action sizes and the existing guards for unrelated palettes are unchanged.

Svemirski and Neonski now use 90% opaque navy and violet cards respectively. This limits the influence of a bright photograph. On Neonski the previous 34% white tint on wide layouts weakened ordinary author names and timestamps. Their lowest computed ratios rose from 3.952 and 3.860 to 12.339 and 9.881.

| Design | Weakest old name stop | New name lower bound | Old mention | New mention |
| --- | ---: | ---: | ---: | ---: |
| Dimni akordi | 3.526 | 14.173 | 3.042 | 14.174 |
| Kraljevska pozornica | 2.944 | 11.833 | 11.757 | 11.757 |
| Svemirski horizont | 1.395 | 14.874 | 1.203 | 15.100 |
| Polarna svjetlost | 1.362 | 4.857 | 12.980 | 12.980 |
| Neonski grad | 1.208 | 15.157 | 1.042 | 16.122 |
| Čarobni sumrak | 3.414 | 13.721 | 2.945 | 15.733 |
| Sjene ulice | 3.320 | 13.344 | 17.283 | 17.283 |
| Mjesečev ples | 3.240 | 13.024 | 2.795 | 13.550 |
| Asfaltni plamen | 3.445 | 13.846 | 14.332 | 14.332 |

These are rounded CSS contrast ratios with child fill, local opacity and composited backing layers. The old column uses individual stops. The new conservative bounds use per-channel minima for light gradients and maxima for dark gradients. For translucent cards the table uses the observed CSS stack, including the Neonski gradient endpoints. The photo itself can vary. A separate calculation with white immediately under each 90% card gave minima of 10.642 for names, 10.855 for mentions and 4.516 for timestamps. These are computed bounds, without pixel sampling of photographs.

## Paired browser evidence

The hidden browser compared 144 pairs at 320, 390, 768 and 1440 by 900 CSS px. Each design had factory settings and a saved #fffbe5 article with #20252a text, each with a reader list before liking and detail after liking. Both included a Premium reader comment with a linked mention and an 85-character token plus a regular author's reply. No document or sampled local excess or control collisions. Like text and thumb pseudo-element, field and placeholder fill stayed unchanged.

Across 2,016 element pairs, font sizes, rounded horizontal positions, widths and heights matched. Seven phone pairs had a 15 to 16 px vertical shift starting at or above the Like row, including five Neonski and two Sjene views. On repeat, four returned to the earlier position and three matched the later one. The cause remains unconfirmed. No tablet or desktop position changes.

Tab from Delete reached the Premium name, then Tab reached the mention. All 20 stops per version had visible focus and hit the intended center. Dimni used 320, Čarobni, Sjene and Mjesečev used 390, Kraljevska, Svemirski and Neonski used 768, and Polarna, Asfaltni and Neonski used 1440. Inspected the Dimni 390 crop before and after, plus focused Dimni 320 and Neonski 1440 after. No activation or submissions.

## Verification

32 targeted tests, 431 full Django tests in 218.372 seconds and 44 Node tests passed. System check and migration dry run clean. The test covers both routes with saved colors and verifies gradient selection against the card. The local GET snapshots used in-memory QA data with logout and rollback. The server restarted after template changes and stopped after comparison. Hidden tabs closed and viewport reset. Local z/work evidence uses the stage-d28e45a- prefix for before.json, after.json, comparison.json (transcribed browser aggregates), targeted, check, migrations, node and suite logs. Other roles, physical touch, hover and other palettes remain separate.
