# Signed-in discovery and shared header checks

2026-12-20, baseline 2cd7fe5. Hidden browser at 320, 390, 768 and 1440 CSS px, each 900 px high. The local server used read-only access to the isolated QA database to seed fresh memory snapshots. Test credentials, category, premium status and unread fixtures changed only in memory. Both accounts signed out. Servers stopped, tabs closed and viewport reset.

## U01 route evidence

The [route checklist](phase102t_user_route_acceptance.md) requires home, post, user and tag searches, guest and following states, populated and empty content, long text, filters, pagination, public search submission and four-width geometry.

- [Guest keyboard discovery](discovery_search_keyboard.md) covers the public search form, three result scopes and the transition to all posts with a tag. [Featured cards](featured_card_readability.md) and [populated discovery](phase102y_populated_discovery.md) cover long titles, author names and paging.
- In the signed-in baseline the reader followed the test author. At each width Tab and Enter opened the following feed and selected an 83-character category and a tag. Both survived Next and Previous, with five and three posts on the respective pages. Clear removed both constraints and retained the following feed. The 320 px category wrapped to 61.58 px high. Its nearest tag remained separate. Filters, metadata links and paging controls had at least 48 px height with no overlaps or horizontal excess. The current feed had one aria-current link.
- The owner who follows nobody entered the following feed with the tag active. All four widths showed the empty message and zero main post links. Clear preserved this state, removed the tag and left the following feed selected. [Earlier owner checks](phase103g_empty_owner_browser.md) also distinguish this state from the owner's published posts.
- After the shared search change a guest submitted a 115-character unbroken query on each width. All three empty messages appeared, with 16 px between the query and scope controls. Document, column, query and paragraph horizontal excess were zero. The first message used 16 px text at 75% #212529 on white, approximately 6.78 to 1. Submitting qa102y then using Tab and Enter on Next and Previous retained the query and all scope, with three and five posts respectively. Both links were 48 px high.

These fixtures cover the core U01 route checklist. Native pointer hover, rasterized contrast and custom theme combinations remain separate. The signed-in filter runs preceded the header change. The final guest queries, paired header checks and Django filter tests covered the changed build.

## Shared controls

The bell previously exposed a font glyph and, when present, a number as its accessible name. Both headers now name it Obavijesti and include the unread count only when positive. The shared search partial also gives dashboard controls the public names and keyboard behaviour.

| Paired CSS measurements | 320 | 390 | 768 | 1440 |
|---|---:|---:|---:|---:|
| Home bell height before | 42 | 42 | 42 | 42 |
| Dashboard bell height before | 44 | 44 | 44 | 42 |
| Both bell heights after | 48 | 48 | 48 | 42 |
| Menu width in both headers | 284.67 | 354.67 | 300 | 300 |
| Dashboard input width, both | 237.67 | 307.67 | 701 | 289.67 |
| Dashboard header with search before | 143.19 | 143.19 | 143.19 | 54.19 |
| Dashboard header with search after | 146.19 | 146.19 | 146.19 | 54.19 |

The bell and profile triggers remained separated by at least 16 px. The 20 px icon retained 92% white over #212529. The 11 px badge retained white over #dc3545, approximately 4.53 to 1. Navigation, menu and document horizontal excess were zero. The dashboard search field retained 14 px #212529 on white, with a light submit icon on the dark navbar. The input and button share a one-pixel seam. The desktop geometry stayed unchanged. Dashboard keyboard focus intentionally gained an inset blue outline at every width.

Tab from search reached the bell, Enter opened the dropdown and Escape returned to the collapsed trigger on both headers. The empty owner menu also passed on home at all four widths. A 320 px viewport crop showed the unread badge and menu. Tab and Enter marked the two synthetic notices read. Both headers subsequently exposed Obavijesti without a badge. Icon glyphs in individual notification links are separate from the trigger name.

Dashboard Escape from Submit previously left focus on the document body. It now restores the search toggle at all four widths. Keyboard submission from desktop settings and the 320 px public header returned the expected results.

## Verification

Django check and migration dry run passed. All 318 Django tests passed in 119.558 seconds and all 12 Node tests passed. Django warned about the absent staticfiles collection directory. Local z/work evidence includes signed-header-comparison.json and signed-header-{check,migrations,node,suite}.txt.
