# U07 populated category controls | 2026-12-12

## Reproduction and limits

Use six synthetic options across three groups including an eight-character name and a 100-character unbroken name. Compare dashboard new and edit, standalone new and edit against e848cf3 in IAB at 320, 390, 768 and 1440 CSS px, height 900. The dashboard rendered the entire long name on one line inside an overflow panel. Document width alone missed the defect.

| Width | Dashboard scroll excess before / after, both forms | Dashboard long label after, width x height | Standalone edit long label after, width x height | Standalone new select width x height, both runs |
| --- | --- | --- | --- | --- |
| 320 | 529 / 0 | 196.521 x 52.083 | 172.521 x 52.083 | 256.667 x 48 |
| 390 | 494 / 0 | 266.521 x 48 | 242.521 x 48 | 326.667 x 48 |
| 768 | 305 / 0 | 310.021 x 48 | 195.896 x 52.083 | 280.042 x 48 |
| 1440 | 460 / 0 | 154.354 x 65.104 | 119.854 x 78.125 | 600 x 37.333 |

All 16 pairs had zero document excess. After the change, no measured category ancestor, label or control had horizontal excess. No pairwise intersections between sampled category control and label rectangles. The select already had zero scroll excess despite clipping long text. It keeps native keyboard behavior. A visible, aria-hidden copy displays the full selected text only when needed. Home hid it for the short choice and ArrowDown showed the exact long choice, with a 4 px gap and heights 63/63/63/42 px. The native menu itself remains browser controlled.

## Layout and focus

- Panels below 310 px use a single column. At phone and tablet widths the associated clickable radio labels now measure at least 48 px high. The short label was 13.021 px. The indicator stays 12.479 px square. Dashboard tablet and desktop retain two columns.
- Intentional desktop changes include wrapping the former 617.531 px dashboard label and moving neighboring content vertically, a conditional full-name line block on standalone new, room for the focus outline and a darker unselected border. The desktop short label remains 45.344 x 13.021 px. Standalone edit desktop short and long geometry matched on fresh navigation. An immediate tablet-to-desktop resize sample still showed 48 px labels during layout adjustment. Absolute Y positions during scrolling or editor initialization are not invariants.
- Sampled radio labels keep system-ui 11.84 px, weight 500, line height 13.024 px. Select and label keep system-ui 16 px, weight 400, line height 24 px. Text and WebKit fill are #212529 on white (15.426 to 1). The copy uses 14 px with the same ink. Unchecked white radios now use #6c757d instead of #dee2e6 (4.689 vs 1.302 to 1 against white). Checked fill remains #0d6efd.
- ArrowLeft and ArrowRight switched the two choices in each radio form. Focus-visible uses a 2 px #084298 outline with 2 px offset (9.362 to 1 against white). The leftmost radio previously met the clipping edge on standalone edit at 320. The new 5 px clearance contains the ring. Dashboard positions sampled mid-scroll were checked again from a label click and arrow keys. Inspected IAB viewport screenshots in CUA output include scrolled standalone edit 320, scrolled dashboard new 390/768/1440 and standalone new 320. No standalone PNGs.

## Persistence and validation

At 390, click the short label on dashboard edit, select the long option with ArrowRight and save the draft with Enter. The draft list returned. Standalone edit showed the long selection. Click the short label there, save with Enter and reopen dashboard edit. The short choice was checked. The database confirmed the short choice and original title and body.

Dashboard edit now validates the required category before publication, including future publication. Drafts still permit an empty category. Both dashboard paths use the validated form relation. Category errors are linked to their groups. The regression test covers blank creation, missing, blank and invalid edit choices, unchanged draft data and retry with a 100-character category. Native scheduled and published transitions remain separate work.

Ten targeted tests and all 279 Django tests passed (full suite 61.675 s). System check passed and no migrations were detected. Logout, viewport reset, tab closure and server shutdown verified. Guarded cleanup removed temporary account 2690 with its profile and status, draft 295 and categories 3 through 8. Owner 2673 was unchanged.

Local evidence under `z/work/u07-category-` includes `fixture.json`, `before.json`, `after.json`, `comparison.json`, `cleanup.json`, `targeted.txt` and `final-{check,migrations,suite}.txt`. The browser files contain transcribed CUA samples and calculated deltas. They do not contain a full DOM export.

U07 remains partial. Continue with editor tools, native publication, scheduling, trash and cancel paths, and remaining autosave cases. This fixture does not establish full design acceptance.
