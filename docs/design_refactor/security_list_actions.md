# Account safety lists on mobile and desktop

Compared with 1c3fe61. The security tab displayed user names but repeated the same button names for every blocked or restricted account. Both actions now include the corresponding @username in the accessible name and confirmation question. The visible label still starts the accessible name. Empty alt text suppresses redundant avatar announcements. The form method, ownership checks and confirmation decision are unchanged.

## Measurements

Used a signed-in disposable owner, two blocked accounts and two restricted accounts, including 120-character handles and unbroken 80-character blog names. The Django client followed each removal redirect in memory, then logged out and rolled back. Served read-only snapshots on loopback with form submission disabled and restarted after changing the template.

At 320, 390, 768 and 1440 by 900 CSS px, compared both lists empty, both populated, after unblocking the long handle and after also lifting the long restriction. All 16 pairs matched in measured row, image, text, action and message geometry, fonts, fills and backgrounds. No document or list/message horizontal excess or measured row collisions. Buttons were 81.69 and 131.31 wide and 48 high through 768, 30.33 high on the 1440 desktop. No desktop layout changes. All 36 sampled actions now name their account. The security tab description and returned success messages are unchanged.

On white, system UI names at 16 px measured 15.426 contrast. The 14 px handles at 75% opacity measured 6.781. Unblock at 14 px measured 4.528 both at rest and in the settled inverse focus state. Lift restriction measured 7.778 at rest and 12.883 focused. The blue outline measured 10.930 against white. At 768 the second unblock target reached the viewport bottom, so the complete outer ring is not established at that stop.

From the export link, Tab reached the four actions in order then the deactivation link. All 20 stops per build had visible focus and a center hit after scrolling settled. Inspected the scrolled 320 viewport. Enter and dismiss on each long-account action retained focus and all four rows. The regression test checks names, prompt targets and removal of only the selected account even for identical display names. No deactivation or deletion performed. New deletion requests remain unavailable as documented in [account recovery](account_confirmation_retry.md).

Closed the hidden tab and reset the viewport. Local z/work/security-list-before.json and security-list-after.json contain fixture pages. security-list-comparison.json holds transcribed measurements. Six targeted tests, 396 full Django tests in 257.996 s, 31 Node tests, system check and migration dry run passed. Existing warning about missing collected static files.
