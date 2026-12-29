# Empty comment threads over photographs

2026-12-29. On Stara aleja the light restriction notice became hard to read where the photograph brightened behind it. The heading and notices on two other dark photo cards also relied on a translucent tint. Ružičasti vrt already protected the notices but left the heading over the photo.

## Factory colors

The new backing follows the text width and extends 3 CSS px around it, including on desktop. It covers the direct heading and, except on Ružičasti vrt, direct small muted paragraphs. It leaves individual replies, forms and reaction controls alone. The heading also appears on populated threads. Both the body color and the content background must match the factory settings.

| Design | Heading fill | Notice fill | Local backing | Heading contrast | Notice contrast |
| --- | --- | --- | --- | ---: | ---: |
| Ružičasti vrt | #66575a | #66575a | #fff1f4 | 6.223 | 6.223 |
| Staza prema vrhovima | #f2e3ce | #e8d7bc | #2a2119 | 12.522 | 11.186 |
| Mistična laguna (misticno_jezero) | #f5e9ff | #e9d5f7 | #2a123e | 14.334 | 12.216 |
| Stara aleja | #f7ede0 | #ead8c3 | #251d18 | 14.314 | 11.919 |

These ratios use the browser's actual text fill and first opaque backing. The former tints varied with the photo, so the table makes no claim about a single previous pixel contrast.

## Browser verification

Compared the blog list and detail against 6b1803d at 320, 390, 768 and 1440 by 900 CSS px. Django rendered synthetic GET snapshots in memory and logged out before rolling back. The hidden browser could only read them. Guest, restricted and signed-in comments-disabled cases each had an empty thread, a role-specific notice and no comment field. The restricted reader saw a static reaction count, the other two roles a button.

- Of 168 factory pairs, 96 changed as intended. All 72 comparison views of Ponoćna elegancija, Jedro u suton and Nebeska klasika matched.
- All 192 custom pairs matched. Each of the four themes used #123abc for body text and content background separately. An earlier disabled-comments fixture replaced the palette when saving preferences. Its 32 affected comparisons were discarded. The final run supplied both settings and asserted the active color in both rendered contexts, using the original base template in memory for the baseline.
- Across 360 pairs the sampled text, fonts, fills, x/y positions, heights and reaction controls matched. No document, thread, action row or sampled item horizontal excess or sampled overlaps. On Stara aleja the restriction notice wrapped to two lines at 320 and one at the other widths.
- Enter on the detail comments link at 390 reached the heading on all four restricted pages before and after. All 12 heading and paragraph centers per build passed hit testing. Inspected the Stara aleja 390 scrolled viewport and a 320 guest crop on Mistična laguna. The separate calendar retains its local horizontal scroll.

## Checks and boundaries

Passed 45 targeted Django tests, 402 full Django tests in 199.047 s, 31 Node tests, system checks and migration dry run. The initial test account inherited a custom #f4ebff body color for Mistična laguna. The regression test now supplies factory settings explicitly. The palette guard still rejects that custom color.

Local evidence in z/work includes photo-roles-before.json, photo-roles-verified.json, photo-roles-comparison.json (transcribed browser aggregates) and photo-roles-{targeted,check,migrations,node,suite}.txt. Viewport reset, tab closed and port 8017 released. The comparisons establish preservation for the tested custom palettes. Arbitrary custom contrast, populated thread variants, physical touch and actual submissions remain outside this check.
