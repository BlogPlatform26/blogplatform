# Registration, activation and password recovery

2026-12-14. U02 and U03 browser evidence against a184529. One temporary account in the isolated QA database, localhost only, mail held in memory. An ephemeral test helper followed the generated links for the fixture and issued a past-dated reset link. No helper is shipped. No external delivery, production challenge or legal consent was exercised.

## What the visitor can do

- At 390 px Enter submitted a taken name and mismatched passwords. Correcting both created a pending account. On a subsequent duplicate email attempt, the form now reports the duplicate once without also saying the field is empty. The required field still rejects an empty address.
- From the focused username, Tab reached blog name, email, password, reveal, confirmation, reveal, submit and login with visible focus. The browser reported five missing description references for the original two-error case and three for reset mismatch. The corresponding fields now resolve their help and inline error IDs. The username hint is visually hidden. Its hidden text width is excluded from visible overflow.
- Resend delivered to the local outbox. The activation link opened author onboarding. After logout an expired reset link offered a fresh request. The emailed reset link opened both fields. Mismatch showed an inline error, matching values completed the change, reuse failed and the new password allowed login. The test account was logged out again.
- Invalid activation previously opened a bare fragment without an action. Both invalid activation and invalid reactivation now have a login action in the public shell. Resend success appears once. These observations do not cover a successful reactivation or a pending change of email.

## Paired browser measurements

Widths in CSS pixels, height 900. Values in each cell show before and after.

| Measurement | 320 | 390 | 768 | 1440 |
| --- | --- | --- | --- | --- |
| Local excess of long activation address | 537 to 0 | 467 to 0 | 561 to 0 | 241 to 0 |
| Resend width | 207.33 unchanged | 277.33 unchanged | 182.71 to 486.75 | 502.67 to 498.67 |
| Resend height | 61.33 unchanged | 37.33 to 48 | 61.33 to 48 | 37.33 to 48 |
| Registration submit width, unchanged | 183.33 | 253.33 | 412.07 | 686.66 |
| Reset submit width, unchanged | 223.33 | 293.33 | 246.71 | 566.67 |

Zero document excess and no overlapping control pairs on sampled cards. Registration and reset submit heights remained 48. Desktop changes are intentional. The activation card now respects its 620 px cap, addresses wrap, login links on registration and activation have 48 px minimum height and the invalid reactivation action grows from 37.33 to 48. The new reset confirmation hint adds vertical space. Registration and reset errors at 14 px on white changed from #dc3545 to #a32032 (4.528 to 7.473). The invalid reactivation heading changed from #ffc107 to #212529 on white (1.630 to 15.426). Sampled submit labels retained 16 px white on #0d6efd (4.501). The 18.4 px bold address remains #212529 on white.

## Verification

Reviewed six card captures in the hidden browser using the final Django templates with synthetic GET contexts. Long address and single confirmation at 320 and 1440, registration and reset errors at 390, invalid activation at 320, invalid reactivation at 768. These are card crops, including content below the fold, separate from the earlier route interactions. No PNG retained. Temporary viewport reset and test tab closed. Local port 8017 verified free.

303 Django tests passed in 371.155 s, 12 Node tests passed, check clean, no migration changes. Local z/work evidence includes u02-entry-fixture.json, u02-u03-flow-comparison.json (transcribed samples), u02-u03-flow-cleanup.json, u02-u03-flow-node.txt and u02-u03-flow-final-{check,migrations,suite}.txt. Removed fixture 2704 and its six verified QA events. All 88 pre-existing events and fixture 2673 bio were preserved.

## Login and reset request follow-up

2026-12-14 against 12e06fe. Eight pairs at 320, 390, 768 and 1440 by 900 CSS px. Hidden browser GET fixtures rendered the actual templates with a login failure or bound invalid email form. Login alerts fell from two to one with role alert. The reset email description now resolves to its Django error list at every width. Error fill at 14 px on white changed from #dc3545 to #a32032 (4.528 to 7.473). Login error fill stayed #58151c on #f8d7da. White 16 px submit text stayed on #0d6efd. At 320 the browser autofilled the synthetic login fields, black on #e8f0fe.

Both login links increased from 21.33 to 48 px high with unchanged widths of 155.98 and 89.53. The card gained 48 px in height, intentionally including desktop. Removing the duplicate also moved the card up on failure. Reset card heights and both forms' control widths, fonts, text fills and backgrounds stayed stable. Zero document excess, no local excess above 1 px or control intersection above 1.1 px (allowing the shared input border). Inspected login crops at 320 and reset crops at 320 before and 390 after. Viewport reset, hidden tabs closed, server stopped. The new focus-visible outline still needs native keyboard verification.

311 Django tests passed in 117.865 s, 12 Node tests passed, check clean, no migration changes. Actual invalid POST responses tested separately in Django. Local z/work/u02-access-comparison.json contains transcribed readings alongside u02-access-node.txt and u02-access-final-{check,migrations,suite}.txt.
