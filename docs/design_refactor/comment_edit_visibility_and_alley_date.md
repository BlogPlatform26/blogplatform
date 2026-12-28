# Inline editor visibility and Stara aleja publication date

## Signed-in reader, 2026-12-29

Compared f8711b9 with the changes here. Local signed-in Django responses used synthetic accounts, one liked post and one long, unbroken reader comment per design. The browser received GET-only snapshots after logout and rollback of the in-memory QA data. Submission was disabled. The two routes were the blog list and post detail. Each ran at 320, 390, 768 and 1440 CSS px wide and 900 high in the in-app browser.

The eight designs were Iznad oblaka, Zlatni horizont, Polarna svjetlost, Planine u magli, Ponoćna elegancija, Neonski grad, Šumska svjetlost and Stara aleja.

### Opening and cancelling

The initial resize sweep showed no overflow. A separate fresh opening at each width exposed a scroll failure even with visible keyboard focus. On both Stara aleja pages at 320 the textarea spanned y870–956 and the form ended at 1012 after scrolling settled. Its center was unreachable without further scrolling. The editor now checks the form bounds after focus and caret placement and centers a clipped form immediately. This shared behavior includes desktop, where opening an offscreen control can also change the scroll position. Already visible forms keep native behavior.

- In 64 fresh openings per build, two clipped forms became zero. Both affected fields reached y380–465 and the forms ended at 521. All 64 post-change keyboard paths reached the field, Save and Cancel with visible focus and center hits. Enter on Cancel restored the collapsed edit trigger and focus. Reopening showed the initial text after the temporary replacement. No Save or Delete was activated.
- The separate 64 paired geometry samples had zero document and local horizontal excess and no measured overlaps between the editor field, its buttons, edit and delete controls, header and active reaction. Widths, heights, fonts, fills and background chains matched. One Neonski grad phone edit icon shifted 0.02 px vertically. The four editor actions reached at least 48 by 48 through tablet. Fine-pointer desktop retained 34 px icons and 30.33 px form button heights. Field sizes stayed 16 px through tablet and 12 px on desktop.
- The unchanged resting Save text was white on #0d6efd (4.501). Cancel measured 10.307 on white or 11.862 on the dark Stara aleja surface. Scrolled viewport inspection included Zlatni horizont at 768 and Stara aleja at 320. An additional 320 by 568 detail check used Tab from Comments, Enter on Edit and Cancel. The form ended at 520 and focus returned to Edit.

### Publication date

The factory day, month and year inherited #8e7460 over the photograph with year opacity 0.72. No single baseline ratio is claimed for the photograph. The factory date now uses title ink #5a4335 on a compact #fbf3e7 backing at full opacity (8.334). This intentionally includes desktop. The existing factory guard checks both date colors, effect, style, content background and body text. The live preview stylesheet disables both backing and ink overrides.

In eight factory pairs the December panel measured 74.66 px wide. Outer height, typography, title and vertical positions held, with under 0.011 px horizontal rounding on date text. In 32 more pairs the sampled customized primary, ribbon style, gradient effect and content background matched the baseline. No measured overflow or date/title overlap. Inspected the 320 viewport. These checks do not certify every custom palette, a physical touchscreen or a software keyboard.

## Validation

41 focused Django tests, 398 full Django tests in 168.151 s and 31 Node tests passed. Django check and migration dry run clean. Existing missing collected static directory warning. Local evidence under z/work includes comment-edit-before.json, comment-edit-date-before.json, comment-edit-after.json, comment-edit-comparison.json (transcribed browser measurements) and comment-edit-{targeted,check,migrations,node,suite}.txt. QA tabs closed, viewport reset and servers stopped.
