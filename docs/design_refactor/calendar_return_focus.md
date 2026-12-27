# Keyboard return to a calendar date

2026-12-27, starting at 1bfdcbd. This resolves the lost return position reported in [the earlier keyboard check](calendar_keyboard_navigation.md) for the routes below.

## Behaviour

The base template stores a focused calendar link on the current history entry when activated from the keyboard. It consumes that marker on pageshow, checks for a history traversal and a matching visible destination on the originating URL, and respects focus already placed elsewhere. Focus is synchronous because delaying it by a frame lost fast Tab presses in the first 390 px trial. The browser may restore scroll positions after pageshow. Reveal the date again on the next frame only while it still has focus. An 8 px vertical scroll margin leaves room for the outline.

This deliberately changes keyboard return and the scroll clearance of focused dates on desktop as well as mobile. There is no new history entry or global storage. A 390 px mouse click on day 26 followed by Back left focus on the body. Refresh after return on Default Right at 1440 also left focus on the body. Node tests cover the cached pageshow branch, existing focus, unrelated state, links that changed or disappeared from layout, modified clicks and unavailable history writes.

## Browser evidence

Local guest GETs only, from an in-memory copy of the synthetic database. The December 2026 fixtures had posts on 25, 26 (two) and 27. IAB viewports were 320, 390, 768 and 1440 by 900 CSS px. Planine used the original build before editing. The Default Right comparison served the same final HTML with the new component and scroll-margin rule removed for the control. This used a QA query parameter. Destinations were unchanged.

| Path per width | Before Back recovery | After Back recovery | Following Tab |
| --- | --- | --- | --- |
| Planine, region then Tab to 25, Enter to canonical post 314 | body | 25 | day 26 archive |
| Planine, second Tab to 26, Enter to day archive | body | 26 | post 317 |
| Default Right, Tab from 25 to 26, Enter to day archive | body | 26 | post 321 |

Before the fix, Tab after Back reached the logo in all 12 cases. All 12 now returned to the full date with focus-visible. Five further rapid 390 px archive returns also passed. At 320 and 1440 the right calendar returned close to opposite viewport edges. Hit testing on the upper, middle and lower parts of the date reached the link in both cases. Planine at 390 and Default Right at 320 were visually inspected in viewport captures. The 320 capture truncates the bottom edge in the preview, so the bottom clearance evidence comes from geometry and hit testing.

The browser comparison matched relative grid coordinates, sizes, fonts, text fill, backing and hrefs. Planine used rgb(86,102,122) on rgb(245,248,252). Default Right used rgb(95,82,72) over an opaque rgb(251,246,239) gradient. The sampled links did not intersect siblings or overflow their text boxes. Document horizontal excess and horizontal page movement were zero. Planine's phone region still scrolls by design. Default Right grid scrollWidth exceeded clientWidth by 16, 1, 1 and 0 px in width order both before and after. Keep that local fit check open. Immediate measurements of the initial Tab during scrolling can be offscreen. These checks cover return from a date, without certifying the entire keyboard route, month arrows, desktop target sizes, every theme or browser cache behaviour.

## Verification

Five targeted tests, 378 Django tests in 113.029 s and 25 Node tests passed. Django check and the migration dry run were clean. Django reported the existing missing staticfiles directory warning in the test environment.

Local z/work/calendar-return-comparison.json contains compact transcribed measurements and z/work/calendar-return-final-{targeted,check,migrations,node,suite}.txt holds the logs. The hidden guest tabs were closed, viewport reset and QA port 8017 verified free.
