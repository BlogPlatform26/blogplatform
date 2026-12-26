# U08 account confirmation and recovery

2026-12-26 against a320d20. A rejected deactivation redirected to a fresh form. The 320 px password error appeared at y 118 and the field at y 773. Focus returned to the page. A stored QA username also filled the field intended for the confirmation phrase.

The invalid POST now returns the form with one inline alert. The affected field receives focus, aria-invalid and a description linking the hint and error. The server retains only the fixed confirmation word after a valid phrase and an incorrect password. It never echoes arbitrary submitted text or passwords. A hidden read-only username gives autofill the signed-in identity. The view still operates on request.user. There are no changes to the successful deactivation path or to deletion eligibility.

## Measurements

The hidden browser compared 320, 390, 768 and 1440 by 900 CSS px. The six cases were initial confirmation with and without a password, incorrect phrase with and without a password, incorrect password and the existing deletion information page. A Django client generated the GET and invalid POST responses on an in-memory copy of the synthetic database. The browser saw those rendered responses without CSRF tokens, with submissions disabled.

- 24 pairs and 264 sampled elements per build. Computed child fill and backing including the toggle icon, fields, labels, hints, messages and actions gave a minimum of 4.528 in both builds. New error text measured 9.461 on white. No document or local horizontal excess, or overlapping adjacent controls beyond the shared input group border.
- All 12 error views now focus the field with a linked alert. Previously zero did. The password field and message now start at y 699 and 751 on the 320 px viewport. Inspected before and after crops. The blank confirmation stayed empty and only the validated word appeared after a password error in this browser. Other password managers may behave differently.
- The 12 non-error views retained measured rectangles and fonts. The error views intentionally move vertically on desktop too. Existing controls retained width, height, x position and font. At 320, Tab reached the password toggle, submit and Cancel with visible focus. Enter on Cancel returned to Security. The passwordless error and deletion information return links also reached Security. No deactivation or deletion was submitted from the browser.

## Pending deletion cancellation

A second synthetic user started with an existing pending state. A Django login attempt generated one in-memory message. The notice fit all four widths with minimum contrast 4.501. At 390, Enter on a local QA link invoked the path from that message through the test client. The success notice appeared, the pending timestamp cleared, status became active and the client signed in. After logout the same link showed the invalid-link page and did not open a session. No external message or persistent account change occurred.

The existing deletion information page has no request form and rejects POST. The separate [statistics and account audit](statistics_export_account.md) still applies. Scheduling a deletion would add an account operation that the current settings handler does not provide. This remains an open U08 requirement. Recovery evidence does not establish a working request confirmation.

## Validation

12 targeted tests, 376 Django tests in 91.426 s and 20 Node tests passed. Django check and migration dry run clean. Existing missing collected staticfiles warning. Signed out the temporary clients, closed both measurement tabs, reset the viewport and verified port 8017 free. Local z/work/u08-account-retry-{before,after,comparison}.json contains the server observations and transcribed browser aggregates. The raw fields count includes a CSS selector in the second run. Only the DOM counts above represent invalid inputs. See u08-account-retry-{targeted,check,migrations,node,suite}.txt for validation.
