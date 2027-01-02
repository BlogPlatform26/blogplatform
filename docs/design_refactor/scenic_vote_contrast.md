# Polls and quizzes on photographic backgrounds

2027-01-02. U05 against e2635db. On Vodopad, Planine and Nebeski the saved light ink landed on a nearly white post card. On Zlatni horizont the theme overrode the incorrect-answer alert with pale text. Some factory options and guest login links also lacked contrast.

## Repair

Six themes now use an opaque local surface for the login prompt, form and results. The scenic themes reuse saved article colors where readable. Low contrast choices fall back to a readable theme color or black or white. The quiz feedback uses the alert foreground. Login links are underlined and button colors swap immediately on hover. These color changes intentionally include desktop. Voting, layout, fonts, selected and correct answer badges and the two control themes stay unchanged.

## Measurements

A guest, owner and previously voting reader each saw the list and both details. A poll with one vote and a wrong quiz answer included an 80-character word. Each of the 99 Django responses per build was measured at 320, 390, 768 and 1440 by 900 CSS px. Saved cases used #182033 and #eef4ff.

Compared 1,848 text samples across 396 paired views. Computed text fills were composited over ancestor backgrounds. Before the fix, 286 samples could have a photograph underneath, so they are excluded from baseline ratios. Of the 1,562 remaining samples, 585 were below 4.5. After the fix all 1,848 had resolved backgrounds and ratios of at least 5.342. The table shows minimum ratios. The final four columns are after the fix.

| Design | Before with photo unresolved | Before below 4.5 | Before known | After | Option | Submit | Login | Incorrect |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vodopad_u_magli | 26 | 13 | 4.093 | 5.479 | 5.479 | 7.788 | 7.788 | 10.217 |
| planine_u_magli | 26 | 13 | 4.282 | 5.342 | 5.342 | 7.217 | 7.217 | 10.217 |
| nebeski_mir | 26 | 105 | 4.353 | 6.591 | 6.907 | 6.907 | 6.907 | 10.217 |
| zlatni_horizont | 52 | 8 | 1.044 | 6.591 | 14.35 | 12.959 | 12.959 | 10.217 |
| iznad_oblaka | 52 | 18 | 4.021 | 6.591 | 7.224 | 7.224 | 7.224 | 10.217 |
| sumska_svjetlost | 26 | 113 | 3.538 | 5.499 | 5.499 | 9.042 | 9.042 | 10.217 |
| zlatno_polje | 0 | 0 | 6.591 | 6.591 | 9.16 | 11.808 | 6.639 | 7.274 |
| polje_lavande | 0 | 0 | 6.591 | 6.591 | 9.576 | 8.531 | 9.576 | 8.565 |
| vodopad_u_magli saved | 26 | 105 | 1.004 | 6.591 | 14.707 | 14.707 | 14.707 | 10.217 |
| planine_u_magli saved | 26 | 105 | 1.051 | 6.591 | 14.707 | 14.707 | 14.707 | 10.217 |
| nebeski_mir saved | 26 | 105 | 1.091 | 6.591 | 14.707 | 14.707 | 14.707 | 10.217 |

All measured x and y positions, dimensions, font families, sizes, line heights and weights matched. No document or local horizontal excess, sibling option, form row or result intersections on either build. Foreground or background chains changed for 1,320 samples. Zlatno polje and Polje lavande had zero changes. Labels and submit controls were at least 48 px high through 768.

## Interactions and checks

At 390, clicking the long label selected the first radio. ArrowDown checked and focused the second and Tab reached the submit button with visible focus. All eight original paths passed again, plus ten additional paths. Tab then Shift+Tab restored the guest login focus on nine quizzes. All nine desktop poll buttons reversed colors on hover with a minimum ratio of 6.907. Inspected scrolled phone viewports including the Zlatni horizont alert and the saved Planine form, and compared the saved Nebeski result at 1440. Browser fixtures showed the wrong-answer state. Django tested both alert outcomes. No browser submission. See [vote persistence](reader_votes_and_restrictions.md).

Passed 20 targeted tests, 444 Django tests in 239.738 seconds, 44 Node tests, system check and migration dry run. Existing missing collected staticfiles directory warning. Used separate GET servers before and after the edit, with an in-memory backup of the isolated QA database, logout and rollback. Stopped both, closed hidden tabs and restored the viewport. Local z/work evidence uses the scvote-e2635db- prefix with fixtures.py, vpre.json, vpost.json, comparison.json (transcribed browser aggregates), targeted, check, migrations, node and suite logs.

Keep short article reactions over actual photographs and vote states on other backgrounds separate. Reuse [previous guest and restricted reader checks](scenic_reader_roles.md) for longer articles below the photo.
