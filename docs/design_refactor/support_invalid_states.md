# U12 support retry and legal navigation

## Invalid category and contact

A rejected category used to display Kvar as the first selected option. Resubmitting without touching it could silently change the category. The retry select now shows a disabled prompt, requires an explicit selection on this error and points to its own short error via aria-describedby and aria-invalid. The message no longer repeats arbitrary input. An omitted optional type still defaults to Kvar. A valid Prijedlog selection survives email validation. Errors are server rendered and refresh on validation.

Django rendered invalid category, invalid category plus email, invalid email with a valid choice and invalid email with no type for a guest and a signed-in reader. The long invalid category was 82 characters. All 16 invalid requests across both versions returned 400 with the expected errors and zero reports or messages created. The QA server exposed GET snapshots with form submission disabled, using a memory copy of synthetic data and locmem mail. The baseline used the 17a1d86 retry template and Django's original invalid choice message.

The hidden browser compared 32 pairs at a viewport height of 900 CSS px. Both roles yielded the following measurements.

| Width | Select width | Type error height before | After | Submit displacement on type error |
| --- | --- | --- | --- | --- |
| 320 | 223.333 | 144 | 48 | −96 |
| 390 | 293.333 | 96 | 48 | −48 |
| 768 | 550.750 | 72 | 24 | −48 |
| 1440 | 606.667 | 72 | 24 | −48 |

The shorter error intentionally moves subsequent fields up on desktop too. The email-only cases had no submit displacement. Sampled fonts, text fills, backgrounds, x positions, widths and control heights matched. No document or retry card excess, overlap of successive elements or horizontal overflow in measured labels, errors and multiline controls. A long address scrolls inside its single-line input. Browser contact text was masked, so value retention relies on the bound Django response. The inspected 320 crop shows both errors and the full form.

- Error list text at 16 px on white measured 9.461 to 1 (#842029). Ordinary labels and fields measured 15.426 to 1 (#212529). The select retained the arrow image over white. The select, title, email and submit controls were 48 px high.
- For both roles at each width, Shift+Tab from title focused the invalid selector. End chose Prijedlog and cleared native invalidity. Tab returned to title. All observed centers were unobstructed with visible 2.667 px #084298 outlines. Server tests confirm that correcting the category clears only its error on the next invalid response.
- Actual pointer hover and held press on both submit buttons were measured for guests at all four widths and the reader at 1440. White text on the search sidebar measured 9.362 to 1 in both states (#084298). Retry measured 5.839 on hover (#0b5ed7) and 6.438 on press (#0a58ca). Both were 48 px tall through 768. Desktop sidebar height remained 30.333 px and retry stayed 48 px. Releasing on invalid forms focused title or the required category, with no submission.

## Representative route acceptance

The [U12 route requirement](phase102t_user_route_acceptance.md) covers long documents, navigation and support validation without external messages. This check completes its representative evidence together with the following records.

- [Terms, privacy and content rules layout](phase103v_legal_phone.md), [sidebar targets and keyboard paths](legal_navigation_targets.md) and [role-specific footer navigation](footer_navigation.md).
- [Phone controls](phase103x_support_controls.md), [tablet form width](home_tablet_support_layout.md), [submit contrast](support_submit_contrast.md) and [keyboard, required errors and focus](support_field_focus.md).
- [Server workflows](support_server_acceptance.md), [browser success](support_browser_acceptance.md) and [retained values and corrected submission](support_retry_fix.md).

No external mail was sent. Legal wording, live delivery, every custom theme and assistive technology output remain outside this evidence.

Eight support tests, 371 Django tests in 99.632 seconds and 20 Node tests passed. Django check and migration dry run clean. Existing missing collected staticfiles directory warning. QA clients logged out and fixtures rolled back, viewport reset, hidden tab closed and listener stopped. Local evidence in z/work includes u12-support-states-server.json, u12-support-states-comparison.json (transcribed browser aggregates) and u12-support-states-{targeted,check,migrations,node,suite}.txt.
