# Today on photographic calendars

2026-12-26 against 1c21a4b. On 390 px screens Tab from the 25th to the 26th left part of the focus ring outside the local scroll region in eight designs. The Polar capture still lost 9.33 px after the viewport settled. The region now scrolls just enough to expose the focused date. This applies to shared calendar links when their container actually overflows. It does not change the document scroll position horizontally.

Today now has a local backing in these eight themes. The Neon gradient remains above a solid base. A link has an underline, stronger hover and press treatment and an inset keyboard outline. The date without a post has no underline. These visual changes intentionally include desktop. Shared sidebar and special grid markup identifies today with aria-current="date". No day, archive or month destinations changed.

## Paired browser evidence

The hidden browser rendered 320, 390, 768 and 1440 by 900 CSS px. Guest list fixtures included no post today, one today and two today. The fourth fixture was the single post detail. Each had a post yesterday. All data came from a rolled-back in-memory copy of the isolated QA database. Synthetic GET pages were served locally. Navigation was suppressed during the held button checks.

| Design | Today foreground / backing | Contrast | Right clearance at 390 before / after, px |
| --- | --- | ---: | ---: |
| Planine | #455364 / #e2eaf4 | 6.472 | -30.7 / 1.3 |
| Vodopad | #2f382d / #dde6d6 | 9.490 | -24.7 / 1.3 |
| Nebeski | #1e293b / #ffefc4 | 12.815 | -26.7 / 1.3 |
| Iznad | #6b5261 / #f8e9f1 | 5.963 | -23.3 / 0 |
| Zlatno | #3d2404 / #ffecbc | 12.376 | -24.7 / 1.3 |
| Neonski | white / gradient on #17082f | at least 9.33 in sRGB | -30.7 / 1.3 |
| Forest | #4f6144 / #e1efd5 | 5.601 | -24.7 / 1.3 |
| Polar | #123047 / #f1fbff | 12.980 | -24.7 / 1.3 |

Clearance is a sample immediately after focus. Layout settling can change available width. Inspected Polar 390 and 1440 viewport crops. No pre-change contrast claim uses a body fallback behind a photograph. After the change, ratios use computed text fill on the cell. The Neon bound uses the maximum endpoint channels (255, 208, 255), maximum alpha 0.26 over (23, 8, 47) and upward rounding with an extra unit to (85, 61, 103).

All 128 pairs retained dimensions and grid-relative offsets within 0.1 px, fonts, element types and hrefs. No cell intersections, document excess or day text overflow. The horizontal phone scroller remains intentional. Eight Polar tablet and desktop samples changed from white to dark blue ink. All 32 single-link keyboard paths exposed today and yesterday fully in both directions with page scrollX zero. Hover and actual held :active were observed on all eight 1440 fixtures. Active text and backing matched the normal state. Multi-post links target the day archive. Actual Back focus restoration, wider hit targets, other dates and theme variants remain separate.

Five targeted tests, 377 Django tests in 114.496 s and 20 Node tests passed. Django check, dry-run migrations and diff check clean. Viewport reset, measurement tabs closed, QA server stopped and port 8017 verified free. Local z/work/photo-today-{before,after,comparison}.json includes HTML destination checks and transcribed browser aggregates. A multi-post day has a map key with a null value, so the single flag uses the actual href. Final logs use photo-today-final-{targeted,check,migrations,node,suite}.txt.
