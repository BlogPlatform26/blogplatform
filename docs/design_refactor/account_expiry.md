# U03 expired links and account notices

2026-12-17 against c653399. The hidden browser used a fresh memory snapshot of the isolated QA database per run, synthetic accounts, local memory mail and a temporary mailbox helper. Each expired link used the application's generator with its issue time set one minute beyond the configured age limit. The helper checked validity at issue and expiry at the real clock before handing the link to the browser. The pending-deletion status was set on a temporary fixture. No deletion request or removal ran.

## Account outcomes

- Expired signup kept the new account inactive. Expired reactivation kept the other account signed out with its pending-deletion status. Tab reached the return action and Enter opened login in each case.
- A login attempt at 390 displayed the pending-deletion card. The one message went to the original address. Opening its fresh link cancelled the pending status, cleared both timestamps and signed in the test user.
- The expired change link showed an error on the user's blog while the original address remained confirmed and the proposed address remained pending. Dismissing the error with Enter returned focus to Resend. Enter requested a fresh link for the proposed address. Following it confirmed that address and cleared the pending value. Readback verified both final logouts.

These cases complete the recorded U03 core paths together with [registration, activation and reset](registration_activation_recovery.md), [reset result pages](phase103r_reset_result_pages.md), [email conflicts and expiry](account_mail_confirmation.md) and [keyboard recovery and reuse](account_keyboard.md). External delivery, deletion itself and provider-specific email clients are outside these tests.

## Layout and focus

Widths in CSS pixels at 900 high. The first three rows describe the standalone cards before changing the shared messages. The last two rows compare the shared messages before and after the fix.

| Surface | 320 | 390 | 768 | 1440 |
| --- | --- | --- | --- | --- |
| Expired signup | 272 | 342 | 584.08 | 596 |
| Expired reactivation | 232.67 | 318 | 560.08 | 596 |
| Cancellation instructions | 232.67 | 318 | 560.08 | 696 |
| Home success and blog error | 280.67 | 350.67 | 728.67 | 1400.67 |
| Dashboard error with and without pending address | 304.67 | 374.67 | 752.67 | 1424.67 |

The two expired cards had a 116.43 by 48 return link. The instructions had a 147.53 by 48 link. The minimum preceding gap was 16. The settled focused labels were white on #0b5ed7 (5.839). Inspected phone card crops at 320 and 390.

Bootstrap previously received an unstyled error class. Both shells now render the danger style with 16 px #58151c on #f8d7da (10.217). Home success retained #0a3622 on #d1e7dd (10.351). Dashboard messages gained alert semantics. The shared close button gained the accessible name “Zatvori obavijest” and an inset keyboard outline. Its focus contrast on success increased from 1.354 to 7.183. The new error outline measured 6.978. The black SVG uses half opacity at rest and full opacity on focus. These presentation and keyboard changes intentionally apply on desktop too.

Across 16 paired states the first message rectangles and all 24 sampled close button rectangles and font sizes stayed stable. All close targets measured 48 by 56 with visible keyboard focus after the change. The pending notice stayed 16 px above the public alert and 12 px above the dashboard alert. No document or measured alert excess. Dashboard cases used actual profile-edit responses with two injected Django messages in rolled-back transactions. At 320 Enter moved focus from the first close button to the second, then to Resend when present or username otherwise. Before the fix focus fell to the document body. Reviewed 320 crops for both shells. General hover, cross-theme and assistive-device checks remain separate.

## Verification

All 316 Django tests and 12 Node tests passed on the final run. System and migration checks passed. The test runner warned about the absent collected staticfiles directory. The first run exposed a missing redirect in the new dashboard test. The corrected test reads the sent notice before checking the later address conflict. Local evidence in z/work includes u03-timeout-state.jsonl (13 checked readbacks), u03-timeout-comparison.json (transcribed samples), u03-timeout-retry-node.txt and u03-timeout-retry-final-{check,migrations,suite}.txt. Viewport reset, temporary tabs closed and server stopped.
