# Pending email and reactivation

2026-12-14. U03 and U10. Baseline 6bf62e5. Local synthetic templates and test-only accounts, with all outgoing mail held in memory.

## What broke

A fixed notice covered the public and dashboard navigation even with a short address. A long address moved the entire resend button past the right edge at 320 and 390. The document still reported zero horizontal excess. Both pages now use one notice after the navigation, with a wrapping address and a separate POST form.

A profile update also saved the proposed email before confirmation. An initial Django test reproduced this by reading the user back immediately after the edit. The confirmed address now stays in place until the requested change is confirmed. The initial message and resend both refer to the current pending address. An existing request which had already stored the same address remains confirmable. No existing records were rewritten.

Login on a deactivated account or one pending deletion previously displayed both a warning and a card on successful delivery. Failed delivery still showed the success card. Both paths now return one card with a login action and a distinct failure message.

## Paired layout measurements

Hidden in-app browser, CSS viewport height 900. Compared the two page shells with short, long and absent pending addresses, plus reactivation and pending deletion. The temporary server rendered the final templates from synthetic GET contexts. The first deactivated sample included the previous warning. Pending deletion used the card alone in both runs. The failure card was an additional final check at all four widths.

| Before to after, CSS px | 320 | 390 | 768 | 1440 |
| --- | --- | --- | --- | --- |
| Public long address, local excess | 153 to 0 | 121 to 0 | 0 to 0 | 0 to 0 |
| Dashboard long address, local excess | 146 to 0 | 114 to 0 | 0 to 0 | 0 to 0 |
| Public long address, navigation covered | 88.33 to 0 | 88.33 to 0 | 44.19 to 0 | 44.19 to 0 |
| Dashboard long address, navigation covered | 88.33 to 0 | 88.33 to 0 | 88.33 to 0 | 44.19 to 0 |
| Short address, resend height in both shells | 63 to 48 | 63 to 48 | 21 to 48 | 21 to 48 |
| Long address, resend height in both shells | 63 to 48 | 63 to 48 | 42 to 48 | 42 to 48 |
| Reactivation login action height | 37.33 to 48 | 37.33 to 48 | 37.33 to 48 | 37.33 to 48 |

Final sampled documents and notice/card interiors had no horizontal excess or overlap between the measured text and action. The button fits at 171.67 by 48. At 14 px the notice and address fill is #664d03 and the underlined button fill is #144782 on solid #fff3cd (7.213 and 8.411). The original #d9480f was over blurred mixed content, so no single baseline ratio is claimed. Login action remains 147.53 px wide with white 16 px text on #0d6efd (4.501). The 16 px address uses rgba(33,37,41,.75) on white.

Intentional desktop changes include the solid notice in normal flow, content shifting below it when present, the taller action targets and removal of the duplicate warning. Sampled navigation and search dimensions, colors and fonts remained stable including both no-notice controls. Reactivation card body widths remained 231.33, 301.33, 558.75 and 694.67. Inspected crops of the navigation and notices at 320, 390, 768 and 1440, plus success, pending deletion and delivery failure cards on phones. Reset the viewport, closed the hidden tabs and verified port 8017 free. No Chrome or system input.

## Interaction evidence and limits

Django test client POST and GET checks cover profile edit, expiry, resend, confirmation, superseded address, an address taken while waiting, older pending requests, both reactivation paths including expired links, and delivery failure. State and recipients were read back. Pending deletion used a synthetic status only. No account deletion was performed. These are server interactions. Native keyboard, browser submission of these particular flows, actual mail delivery and cross-theme notice appearance remain separate.

310 Django tests passed in 82.819 s, 12 Node tests passed, check clean and no migration changes. The test runner warned that the collected staticfiles directory is absent in this checkout. Local evidence under z/work includes u03-mail-comparison.json (transcribed browser readings), u03-mail-node.txt and u03-mail-final-{check,migrations,suite}.txt.
