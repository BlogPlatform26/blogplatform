# Settings menu and author validation

2026-12-29 against 8b08e3c. The dashboard sidebar retained a full viewport of minimum height when stacked on phones. On a 320 by 900 viewport the six links occupied about 243 px, followed by 657 px of empty space before the selected panel. A saved leap day displayed correctly. The real form problem was that server validation left focus on the page even when the affected field was several screens below the alert.

## Six dashboard tabs

The menu now takes its natural height through 991.98 px, with two columns below 576 and three from 576 through tablet. Menu links, author profile text inputs and the checkbox label have at least 48 px targets in this range. The desktop sidebar retains its previous dimensions. The inset keyboard outline changes intentionally at every width, with white on the active link and #174b84 on inactive links.

Paired Posts, Boxes, Design, Author, Settings and Statistics at 320, 390, 576, 767, 768, 991, 992 and 1440 by 900 CSS px. In all 36 stacked cases the panel now immediately follows the menu. The author panel begins at y 246 instead of 1002 on both narrow phones, 198 instead of 1002 at 576 and 767, and 198 instead of 190 on tablet. No menu or document horizontal excess, missed link centers or overlapping phone or tablet links. At 992 and 1440 all measured link and content rectangles matched. The existing Bootstrap active border shares about 1 px with the previous desktop link. At the four main widths all 24 keyboard stops showed a solid focus outline and Enter on Statistics reached the correct active tab.

## Author profile

Compared the saved form, invalid year, two concurrent errors, overlong nickname and overlong website at the four main widths. Invalid responses now focus the first visible invalid field in form order. At 390 native autofocus alone left the full-name error ending at y 993. The conditional scroll now brings the field and error into view together. All 16 first errors had visible focus and both center hits after settling. The 320 website field moved from y 3313 to about 386 in the viewport. The 16 px message uses #842029 on #fafbfc (9.131). No document or form horizontal excess, sampled label or control collisions or error line overflow. Long values scroll inside the single-line inputs. Error spacing and focus change intentionally on desktop. The 1440 saved form kept its sampled rectangles, fills, backgrounds and font sizes.

Compared the shared onboarding wizard separately on saved, date, name plus date and nickname responses. The saved 2000-02-29 date rendered in both forms. Django tests verify retained drafts, no unintended writes on rejection and successful correction. The overlength cases are server fixtures exceeding the normal browser input limits. Inspected 320 and 390 viewports including the original gap, revised menu and scrolled errors. These checks used browser viewports and simulated keyboard input.

Django rendered GET and invalid POST responses on an in-memory backup of the synthetic database with locmem email. Browser snapshots accepted GET only. Signed out, rolled back, restarted the local server after edits, reset the viewport and closed the tab and server. Local z/work evidence includes author-birth-before.json, author-birth-final.json, author-birth-comparison.json (transcribed browser aggregates) and author-birth-final-{targeted,check,migrations,node,suite}.txt.

Passed 22 targeted and 405 full Django tests (113.136 s full), 31 Node tests, system and migration checks.

The existing deletion information page remains GET only. A request confirmation would require a separate account operation. No scheduling or deletion was introduced.
