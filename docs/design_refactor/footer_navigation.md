# U12 shared footer navigation

The shared footer offered registration and login to signed-in readers. It now mirrors the account menu destinations for Moj blog and Postavke korisničkog računa. Guests retain registration and sign-in, with the localized Prijava label. All roles retain Home, contact and the three policy links.

## Layout and colors

The hidden browser compared the footer at 0b22dfc and the revised template using GET snapshots from Django. The 48 pairs covered terms, privacy, content rules and Simple Image, Dark and Litica noći blogs in guest and signed-in states. Each viewport was 900 CSS px high.

| Width | Link height before | Link height after | Footer height change on signed-in terms |
| --- | --- | --- | --- |
| 320 | 15.3–21 | 48 | +189 |
| 390 | 15.3–21 | 48 | +189 |
| 768 | 15.3–21 | 48 | +108 |
| 1440 | 15.3–21 | 26 | +20 |

Heights before are the range across sampled text styles. The initial repair left Prijava only 40.4–42.8 px wide. The final minimum measured width up through 768 was 48. Legal links retained their full column widths. The touch rule also applies on wider layouts with a coarse pointer. Additional signed-in privacy checks at 360, 767, 991, 992, 1024 and 1280 confirmed the fine-pointer breakpoint and no overlap or overflow. Physical touch devices were not measured.

The desktop height increase, role-specific destinations, brighter policy text and white keyboard outline are intentional. The footer top, sampled H1, H2 and post title geometry and styles and link font sizes and families matched. None of the 336 link pairs showed overlaps or document or sampled local horizontal excess. On #111 the legal links changed from 50% white (5.327 to 1) to #ccc (11.758 to 1). The contact address stayed white.

## Keyboard and destinations

- Starting at the last sidebar link on content rules, Tab reached all seven links in order for both roles at all four widths. All 56 before and 56 after observations showed focus-visible. The final outline was solid white at 2 px. Inspected the scrolled guest login viewport at 320, signed-in account link at 768 and desktop footer crop at 1440.
- At 320, Enter from the terms footer loaded all six local destinations for each role with the expected headings. Mail was never activated. The local server served the resulting Django pages at the requested paths. The Django test independently checked the profile redirect to the signed-in user's blog, the account edit page and role-specific links on all three legal pages.
- The server used a memory backup of isolated QA data, restarted after template changes, logged out clients and rolled back the fixtures. The hidden tab closed, viewport reset and server stopped. One focused test, 369 Django tests in 143.167 seconds and 20 Node tests passed. Django check and migration dry run clean. Existing collected staticfiles directory warning.
- Local evidence under z/work includes u12-footer-server.json, u12-footer-comparison.json (transcribed browser aggregates) and u12-footer-{targeted,check,migrations,node,suite}.txt.

This covers the shared footer on the recorded routes. Support pointer and other invalid states, additional design and journey checks remain open.
