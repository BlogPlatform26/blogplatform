# U04 question recovery and touch controls

## What changed

An invalid question used to redirect to a blank author form, losing even a 1,201-character draft. An eligible reader now receives the bound form with status 400 and a linked error. Only the invalid response requests autofocus. A load-time check brings the form into view if the focused field would leave the error or controls near or below the viewport edge. The error appears inline on desktop too. The calendar and author links retain the public detail URL. Valid submissions still redirect. The draft stays in the response and is absent on a fresh GET. Refreshing the invalid POST may prompt the browser to resubmit.

Below 992 CSS px the Back link, owner preview and owner profile save controls have a minimum height of 48 px. This intentionally moves following content where the row grows. Their original heights were 30.333, 30.333 and 37.333 px. At 1440 all measured button coordinates and dimensions were unchanged.

## Before and after

The hidden browser compared Django snapshots from 3c42d1c and the final tree at 320, 390, 768 and 1440 px, height 900. Each server run used an in-memory copy of isolated QA data. Clients logged out and fixtures rolled back. The server exposed GET copies only, with CSRF fields removed, submissions and link activation disabled. No external link or message was sent.

- 48 form pairs covered regular, two-character and 1,201-character states across Default, Dark, Simple Image and Litica noći. Eight invalid POST responses per version created no records or mail. Before, the response followed a redirect and discarded the text. After, all 32 invalid browser views retained the exact length and showed the focused field, its associated error and submit button within the viewport. The 16 px error ink #842029 has contrast at least 8.45 to 1 against the 95% white card over any image, using #f2f2f2 as the lower bound. Line height was 24 px and errors occupied one or two lines.
- Autofocus alone left errors below the viewport in eight 390 px samples. An early focus handler still missed two of eight repeated Dark loads. The final load-aware version passed eight successive Dark checks at 390. Inspected the Litica noći form crop at 390. On Simple Image at 390, Ctrl+End and Backspace shortened the retained draft to 1,200. Tab reached Pošalji pitanje with visible focus. The server regression test separately verifies saving the 1,200-character correction, safe escaping and isolation from a new GET.
- 32 button pairs comprised Back for four reader designs plus guest and owner Simple Image, and two owner settings buttons per width. Fonts, fill, background layers, width and x position matched. The question card's existing sampled element sizes and styles also matched. No document or measured local horizontal excess or sampled overlaps.

## Pointer checks at 1440

Actual hover and held press were measured at unobstructed points on 15 targets. White-text contrast ratios follow the measured solid fills.

| Targets | Hover | Press |
| --- | ---: | ---: |
| Question submit, profile save, wizard next on steps 1 and 2, finish | 5.839 | 6.438 |
| Back to blog | 8.176 | 8.176 |
| Owner preview and answer save | 4.50078 | 4.50078 |
| Delete question | 4.528 | 4.528 |
| Wizard skip and back | 4.689 | 4.689 |

The remaining four targets retained dark ink. Guest login and the long social link used #084298 on the author card and information tile. The selected filter used #084298 against 8% blue on white and the inactive filter used #495057 on white. The local wizard moved through steps 1, 2, 3 and back to 2. Profile save, answer save and the second Next also had focus-visible during the pointer sample. The inert snapshots exercised styling only for destructive and save controls.

## Scope and verification

Together with the [onboarding and skip checks](onboarding_keyboard_skip.md), [owner long content](author_owner_long_keyboard.md), [public content](author_public_long_content.md), [public design checks](author_public_backings.md), [reader submission](author_question_browser.md), [owner actions](author_answer_browser.md), [privacy transitions](author_privacy_transitions_browser.md), [settings recovery](author_settings_retry.md) and [keyboard focus](author_remaining_control_focus.md), these results cover the representative U04 routes in [the route list](phase102t_user_route_acceptance.md). This does not certify every palette, device keyboard, browser or design combination.

Nine targeted tests, 372 Django tests in 109.572 seconds and 20 Node tests passed. Django check and migration dry run clean. Existing collected staticfiles directory warning. The viewport was reset, hidden tabs closed and server stopped. Local evidence in z/work uses u04-author-retry-{before,after,comparison}.json (server observations and transcribed browser aggregates) and u04-author-retry-{targeted,check,migrations,node,suite}.txt.
