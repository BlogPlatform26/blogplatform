# Editor and profile readback

2026-12-13. Paired IAB viewports 320, 390, 768 and 1440 by 900 against 4d1fcf6. Synthetic Simple Pattern account, 90-character name. Local measurements and logs in z/work/u09-u10-editor-*.

U09. Explicit 54/32/24 and date 111 read back as 32/24/13 and 111 before. All four now survive reload and saving a gradient over a pattern. Legacy defaults retained. Automated invalid 97 preserves stored settings. Select and save heights now 48 through tablet, desktop unchanged at 36 and 29.63. Dark text on white and white on blue, 13px.

U10. Duplicate name shows one inline error. Correcting it persisted the blog title and tagline. Menu intentionally overlays the form through tablet. Profile desktop overflow 128 and password form/done tablet 610/595 and desktop 143/128 all became zero. No document or local excess or other control overlaps. Long names intentionally ellipsize including desktop. Password controls intentionally 48 high including desktop, one working eye per field verified by count and first empty toggle both ways. Black 16px on white. Done layout by direct GET only. No password submitted.

The 768 password and 320 navigation crops were inspected in the browser. The open dropdown overlaps one form control by design and Escape dismissed it. On the dashboard the trigger measured 45 high, with menu entries 48 high through tablet and 32 on desktop. The profile field widths remained 248/318/696/840 with the menu open. At desktop the normal profile field and submit retained height 37.33. Password field widths are now 176.33/246.33/199.71/311.66 after removing the nested wrapper. Sampled desktop foreground, backing and font matched on both password routes and editor panels. Profile error markup and element counts changed, so no whole-profile style equality claim.

Local evidence includes u09-u10-editor-paired.json and u09-u10-editor-samples.json (transcribed browser samples), fixture metadata, node and final-{suite,check,migrations}.txt. No screenshot files retained. No credential change, real email or media operation.

300 Django (92.735 seconds) and 12 Node passed, check and migration dry run clean. Logged out, viewport reset, temporary account removed. Remaining variants and full matrix stay open.

## Password change submission

2026-12-16 on cee8045. Django client with CSRF checks enabled and locmem mail. A disposable account existed only in an in-memory copy of the read-only QA snapshot. Guest requests for the form and completion page both redirected. An incorrect current password and mismatched confirmation each returned 200 with one rendered message for the corresponding field. The original password remained valid after both failures. The POST responses did not echo the generated values.

A corrected submission redirected to /password_change/done/ and displayed the success heading. The new password verified and the old one no longer did. The same account could reopen the form without signing in again. After logout the form redirected. Local evidence is z/work/u10-password-change.json. This covers server behavior only. Earlier viewport checks remain separate and the invalid states still need browser verification.

## Password change in the browser

2026-12-17. Compared 9656204 with the template change in the hidden in-app browser at 320, 390, 768 and 1440 by 900 CSS pixels. Each run used a disposable account in memory, a read-only QA source, locmem mail and a fresh server. Both runs ended with a successful correction, the completion heading and a profile return link. Signed out, closed the tab, reset viewport and stopped the server each time.

| Submission | Visible messages | Unresolved description IDs before | After |
| --- | --- | --- | --- |
| Incorrect current password and mismatched confirmation | 2 | 3 | 0 |
| Short, common, numeric password | 3 | 2 | 0 |

Django attaches all three strength messages to the confirmation field. One group per invalid field now gives every message a shared target. Confirmation help is available to assistive technology through a visually hidden description. The 1 px box clips 220 px of text intentionally. The regression test also covers GET and an empty server submission. At 320, Tab from confirmation reached the reveal button with a blue outline. Actual screen reader speech and device keyboards remain untested.

All eight pairs matched for visible field, label, help, button and message rectangles, font size and weight, text fill and backing. Message text used 14 px #dc3545 on white (4.528 to 1). The 320 viewport was visually inspected both times. Document and visible form overflow were zero. Only the existing 1 px shared input and toggle border intersected. No desktop layout change.

Local evidence includes z/work/u10-password-browser-paired.json (transcribed samples) and the matching check, migrations, suite and Node logs. 316 Django tests (87.130 seconds) and 12 Node tests passed. System check and migration dry run were clean.
