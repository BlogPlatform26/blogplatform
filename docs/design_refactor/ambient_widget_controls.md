# Ambient music controls on the shared page

2026-12-29 against 5beeab7. This follows the U09 track picker checks. The guest base template was rendered with synthetic metadata in memory. An inert element with a simulated play/pause interface replaced the audio element before serving the page. Media requests were disabled. No track was downloaded or played.

## Visible controls

Compared short metadata and a title with a 95-character unbroken segment plus a 95-character artist at 320, 390, 768 and 1440 by 900 CSS px.

| Width | Long title excess before | Credit row excess before | Both after | Toggle side after |
| --- | --- | --- | --- | --- |
| 320 | 520 | 628 | 0 | 48 |
| 390 | 502 | 610 | 0 | 48 |
| 768 | 452 | 560 | 0 | 48 |
| 1440 | 452 | 560 | 0 | 40 |

The long artist and license centers were outside their visible area at every width. All 16 link centers across both samples now passed hit testing. No document overflow in either build or final overlaps between the links or between panel and button. The panel wraps and has a viewport height limit with internal scrolling. The fixed panel temporarily overlays page content while open. Inspected 320 px viewport captures before and after.

The title and status stayed 13.12 and 11.52 px. Credit links went from 10.72 to 12 px and from 14 px high to at least 48 px through tablet or 24 px on the sampled fine-pointer desktop. The 40 px desktop toggle size is unchanged. Solid backgrounds, link wrapping, underlines and keyboard rings intentionally apply on desktop too. Against #192338, title, composited status and link fills measured 14.991, 8.985 and 11.039. The white icon on #414cb0 measures 7.278.

## Keyboard and stored state

At all four widths Shift+Tab reached license then artist with visible focus. Escape closed the panel and returned focus to the toggle. Enter changed the icon, status and pressed state on play and pause. A rejected request left Play available and the disabled fixture omitted the widget.

The configured blog volume now supersedes stale browser storage, including when set to zero. A denied resume clears the playing flag. A delayed canplay event cannot restart playback after a manual pause. A pending close timer leaves focused credits visible. Four of five new Node tests failed against the previous script, including 0.83 instead of zero, a stale resume flag and two play calls instead of one. Same-track playback position and different-track isolation passed on both versions.

Passed 21 targeted and 407 full Django tests (112.444 s full), 36 Node tests, system and migration checks.

Local z/work evidence includes silent-widget-{before,after,comparison}.json (browser comparison transcribed), silent-widget-old-node.txt and silent-widget-final-{targeted,node,check,migrations,suite}.txt. No authenticated session. Restarted the QA server after the base template edit, reset viewport, closed hidden tabs and verified port 8017 free. The simulation covers UI state. Audio decoding, device playback, OS autoplay policy and physical touch remain unverified.
