# Rapid keyboard navigation to comments

2027-01-01. U05 on d4df3c5. The [existing heading jump](comment_jump_focus.md) focuses the correct element. With a fast Tab followed by Enter, smooth scrolling to the link could continue past the new focus destination. In a separate visual repeat at 390 on Podvodna tišina the heading started at −48.74 px and disappeared above the screen. After the change it started at 7.93 px with its whole ring visible.

On detail pages the document now uses automatic scrolling while keyboard focus is on the post byline link or action controls. This includes desktop. A trial confined to the Comments link missed an earlier scroll from the preceding stop. The existing click handler, reduced motion handling, markup and color rules are unchanged. A 1440 pointer click on Podvodna focused the heading at 83.9 px without the keyboard ring and retained smooth scrolling.

## Full viewport comparison

Tested Tab from Like for guests and from the author link for restricted readers, immediate Enter on Comments, then Tab from the heading. The table gives heading tops in CSS px before → after. Each viewport was 900 px high. The visible system scrollbar left client widths of 305, 375, 753 and 1425. The exact amount of overshoot depends on timing.

| Width | Litica guest | Podvodna guest | Litica restricted | Podvodna restricted | Jedro restricted | Ponoćna guest |
| --- | --- | --- | --- | --- | --- | --- |
| 320 | −12.4 → 8.2 | −41.1 → 8.2 | −10.1 → 7.9 | −48.1 → 7.9 | 7.8 → 7.8 | 8.3 → 8.3 |
| 390 | −3.7 → 8.3 | −23.7 → 8.3 | −0.7 → 7.9 | −6.1 → 7.9 | 8.2 → 8.2 | 8.1 → 8.1 |
| 768 | 5.1 → 7.8 | −1.6 → 7.8 | 5.1 → 7.8 | −6.9 → 7.8 | 7.9 → 7.9 | 8.1 → 8.1 |
| 1440 | 83.9 → 83.9 | 83.9 → 83.9 | 84.3 → 84.3 | 84.3 → 84.3 | 125.5 → 125.5 | 116.1 → 116.1 |

Ten headings had negative top coordinates before and zero after. Every final link and heading had visible keyboard focus and passed the center hit test. All headings had the solid outline and white 5 px shadow. Tab continued to a focused link in all 24 cases. Smooth scrolling returned when the heading gained focus.

Compared 1,080 detail element pairs across rest, link focus, heading focus, the subsequent whole viewport capture and next Tab. Another 176 pairs covered the Litica and Podvodna lists at rest. Foreground including icon pseudo-element fill, recorded backing layers, opacity, font size and document rectangles rounded to 0.01 px matched. No document or sampled local overflow or intersections over 1 px.

## Guest and restricted contrast

Litica u noći and Podvodna tišina both rendered #a9d2ff over #010611 for the guest Like button, restricted static count, Comments and Open links and associated icons. Contrast was 12.893 at rest and 20.281 for the white focused Comments link and icon. The notice measured 12.524 and 12.096 respectively, the heading 19.682 and 18.485. The guest Like button and navigation links were 48 px high through 768. Desktop measured 25.33 and 25 px. The 21 px restricted count is static. No composer appeared for either role. No reactions or comments were submitted.

## Nebeski mir reload control

Recreated the [saved detail fixture](scenic_comment_names_and_actions.md) at 390 with the same stored #182033 and #eef4ff settings. The baseline HTML length matched 260,518 bytes. The rendered card retained its translucent white backing. The stored background value alone cannot establish the painted surface.

Across ten reloads with whole viewport captures the client stayed 375 px wide, the calendar measured 269 px inside with 348 px scroll width and the post title started at 827.64 px. The gap between the left column and main column was zero. On the last five reloads an additional document clip suppressed the scrollbar. The client expanded to 390 px and the calendar to 285 px. This reproduced both earlier title positions, four at 793.10 and one at 808.44 px with a 15.33 px gap. Use whole viewport captures and compare client widths for layout measurements. No column change was justified by this fixture. Other browsers and devices remain separate.

## Verification

Django rendered in-memory copies of isolated QA data with logout and rollback. Restarted the GET server after editing templates. The final comparison also served a baseline with the exact CSS addition removed after verifying the resulting template against Git. Closed hidden tabs, reset the viewport and stopped the servers. Five focused tests, 433 Django tests in 152.328 seconds and 44 Node tests passed. System check and migration dry run clean. Existing missing collected staticfiles directory warning.

Local z/work files with prefix jump-d4df3c5- include before.json, after.json and paired.json fixture manifests, comparison.json transcribed measurements and targeted, check, migrations, node and suite logs. No physical input or custom palette acceptance beyond the recorded fixtures.
