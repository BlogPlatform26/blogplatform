# Account entry, recovery and email confirmation by keyboard

2026-12-17 against d6793f0. Four paired hidden browser viewports at 320, 390, 768 and 1440 by 900 CSS px. The isolated Django server ran once per version with a fresh memory snapshot of the synthetic QA database, its own cookies, a temporary user, a prefilled pending address and local memory mail. Following a successful reset request the fixture set the test account to deactivated for the next login. An ephemeral local mailbox link followed the application's generated token URLs. Neither the fixture nor the mailbox is shipped.

## U02 entry and recovery

Tab from the navigation registration link reached username, password, reveal, login, reset and registration. Enter on the empty password toggle changed its label and input type, Space restored both and focus stayed on the button. Enter on the reset link reached the request page. Tab reached email and Send. Enter submitted the synthetic address at 390, opened the check-email page and produced one local message.

The reveal icon previously faded through nearly the same grey as its backing. A 390 sample during the 150 ms transition measured rgb(181,186,190) over rgba(108,117,125,.498) on white, or 1.004. The login button for showing the password now switches colors together, including on desktop. Its focused icon immediately measured white on #6c757d (4.689) at all four widths. The resting 16 px icon remains #6c757d on white. The 320 crop shows the empty password field and the focus outline.

| Width | Reveal width | Password width | Email and Send width |
| --- | --- | --- | --- |
| 320 | 44 to 48 | 164.33 to 160.33 | 238.67 |
| 390 | 44 to 48 | 234.33 to 230.33 | 308.67 |
| 768 | 44 to 48 | 393.07 to 389.07 | 246.71 |
| 1440 | 44 | 563.67 | 566.67 |

All these controls remained 48 high. Login and reset control fonts and desktop rectangles matched. The settled focused Send label at 390 was white on #0b5ed7 (5.839). The [earlier form checks](phase103q_auth_forms.md) cover validation and responsive layout and [registration and recovery](registration_activation_recovery.md) covers server errors, keyboard retry, activation and reset. With this pass the recorded U02 form layout, validation and reachability requirements are covered for these fixtures. Consent and external mail remain separate.

## U03 and U10

- Login by Enter on a deactivated account issued the reactivation message without logging in. Tab reached the return action at 147.53 by 48. Enter on that action returned to login. The local email link opened home with a success message. Readback showed an active session, active account and cleared deactivation and deletion timestamps.
- Tab from the user menu reached Resend on both home and profile edit. Both measured 171.67 by 48 with 14 px #144782 on #fff3cd (8.411). Tab proceeded to username and Shift+Tab returned to Resend. Enter sent one local confirmation to the proposed address. The original email stayed in place until the link was followed.
- Confirmation opened the user's blog via the profile redirect, cleared the notice and pending address and stored the new email. Reuse displayed the invalid or expired message with unchanged state. Logout cleared the session. Seven readbacks matched across both runs. Browser expiry by timeout and pending-deletion cancellation remain separate from this successful deactivated-account path. See [server and layout checks](account_mail_confirmation.md).
- Tab reached username, email, blog name, tagline and Save. The username focus shadow at 320 measured 1.414 against white. All five controls now have a #144782 keyboard outline (9.319 on white) with 2 px offset, intentionally including desktop. Inspected before and after 320 crops. Field and button sizes, positions and font sizes matched. Desktop heights stayed at 37.33, smaller widths at 48. This pass did not submit profile edits.

## Checks and boundaries

64 paired focus stops across five surfaces. All final stops had a visible outline in the viewport. No document excess or sampled intersections above the shared 1.1 px border tolerance. At 320 the single-line email input itself reported 220 px scroll width in 207 px before and after. Its box stayed inside the card. With End and the wider available area it measured 223 of 223. The notice itself fit throughout. Submit backgrounds sampled while transitioning varied. No exact equality claim for intermediate colors.

The hidden tabs were closed, viewport reset and server stopped. Local z/work evidence includes u02-u03-keyboard-state.jsonl, u02-u03-keyboard-comparison.json (transcribed browser samples), u02-u03-keyboard-node.txt and u02-u03-keyboard-final-{check,migrations,suite}.txt. All 316 Django tests passed in 112.618 seconds, all 12 Node tests passed and system and migration checks were clean. The test runner warned about the absent collected staticfiles directory.
