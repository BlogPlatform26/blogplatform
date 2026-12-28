# Published video and access to reactions

Ten designs set a 420 px minimum on every article iframe, sometimes reduced to 240 px on phones. The absolutely positioned player escaped its responsive wrapper. This covered text and intercepted clicks without widening the document. At 768 on Iznad oblaka, the wrapper was 250.38 by 200 and the iframe was 420 high. The centers of the following link, like button and comment link all hit the iframe.

## Repair

The shared video iframe now lets its wrapper determine height. The existing 200 px minimum on the visible wrapper, aspect ratio and unrelated iframes are unchanged. This intentionally reduces excess iframe height on desktop too. At 1440 on Iznad oblaka the iframe went from 420 to 320.63 px and matched its reserved space. No other content needed to move. Updated the blog stylesheet version after the first restarted server still produced the old dimensions in the browser.

A column under 200 px already displayed a link in place of the player. The link now has a centered, underlined label on its own solid background independent of the article palette. This treatment is scoped to the narrow fallback. At 320 measured 16 px text fill #084298 on white, contrast 9.362. Previous measured examples include Iznad oblaka 4.021, Simple Pattern 3.568, Polarna svjetlost 3.755 and Šumska svjetlost 3.538. The fallback stays 48 px high.

## Paired browser evidence

A signed-in synthetic reader viewed a blog list and detail page per design at 320, 390, 768 and 1440 by 900 CSS px. Before the CSS change, all ten affected designs had overlap at 390, 768 and 1440 on both routes. The baseline includes the unchanged video rendering from before the independent security list commit. The in-memory Django client rendered the real video component, replaced the external iframe URL with about:blank for host measurements, logged out and rolled back. This does not establish playback, provider keyboard behavior or physical touch.

| Samples | Before | After |
| --- | ---: | ---: |
| Overlap with following body link across 136 views | 60 | 0 |
| Player or fallback fitting its container | 76 | 136 |
| Document or sampled ancestor horizontal excess over 1 px | 0 | 0 |
| Visible narrow fallback instead of iframe | 22 | 22 |

The affected templates were carobna_ljubicasta, iznad_oblaka, neonski_grad, kraljevska_pozornica, polarna_svjetlost, polje_lavande, sumska_svjetlost, svemirski_horizont, zlatni_horizont and zlatno_polje. Controls were jedro_u_suton, misticno_jezero, nebeska_klasika, magazin, simple_pattern, ponocna_elegancija and stara_aleja. Exactly 60 heights changed. No changes in player wrapper rectangles, visible element position or width, measured font size or first font family. The gap to the first body link now ranges from 25.33 to 38.67 px.

- At 320 all 22 Shift+Tab trips from the body link reached the fallback with a 2 px outline, and Tab returned to the body link. Inspected the scrolled Zlatno polje viewport.
- On the 768 Iznad oblaka detail, hit testing now returned the link, button and link respectively. Clicking comments scrolled the heading from y785 to y200 with the new comment field at y276. The existing script scrolls without changing the address. In all ten affected detail views at 768 the click brought the comment field to y76–276. Inspected the resulting Zlatno polje viewport. No likes or comments submitted.
- The Django regression test checks wrapper, player and fallback markup alongside the normalized URL and invalid-host cases. Browser measurements establish the CSS behavior.

## Validation

Viewport reset, hidden tabs closed, loopback server stopped. Local z/work/video-themes-before.json and video-themes-refresh.json identify the routes. video-themes-comparison.json contains transcribed geometry and interaction results. video-themes-detail.json records the ten detail targets. The earlier video-themes-after run still used cached CSS and was excluded. The initial 26 targeted Django tests and 396 full tests passed. Final logs use the video-final- prefix.

On the final version three targeted tests, 396 Django tests in 217.537 s and 31 Node tests passed. System check and migration dry run clean. Existing warning about missing collected static files.
