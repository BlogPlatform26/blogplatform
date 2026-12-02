# Box popup controls and bounded U06 acceptance

Evidence reconciled 2026-12-02 from the completed browser/test run. This reconciliation introduces no new application edit or test run. The tested CSS SHA256 is `84ad25f35dcb284474123c69e3738ce9d525576e531184da66029dc73929e271`.

## Problem and resulting behavior

Box editor popup controls were compact; enlarging them exposed anchored dropdown overflow and a link form that could extend left of a phone viewport. The scoped shared box stylesheet gives popup buttons/inputs and standalone add/direct form controls at least48px height through991.98px. Palette tiles become three48px columns. Dropdowns are centered with bounded height/width and internal vertical scrolling. The link form is centered and contained through600px. Advanced hue controls have48px height.

Popup keyboard focus uses a white2px inset outline plus a dark #111 inset edge, also on the picker's exposed saturation/hue parts. Standalone fields/actions use #084298 with a white gap. Link Insert changes from #53a336 to #276719 with white text: contrast3.153179 to6.906978. White/#111 edge contrast is18.883061. This is measured color-pair evidence, not a claim that every point of an arbitrary picker gradient has the same contrast.

Intentional desktop changes: popup/standalone keyboard focus and the Insert green. Sampled desktop popup node widths/heights remain unchanged within0.001px. Popup x/y depends on scroll and anchor placement and is not claimed identical. Mobile/tablet control heights, palette columns, popup placement and following content positions intentionally change. Main-toolbar changes remain documented separately.

## Paired and final browser evidence

All viewport labels are CSS widths320/390/768/1440, with900px viewport height. Durable raw evidence lives in `C:/Users/mario/Documents/Codex/2026-10-10/z/work/`.

- `box-popups-verified-before.json`:36 clean original direct-editor states, nine popup types at four widths. Keyboard Enter opened the observed menu; earlier coordinate-click samples with ambiguous menu identity are excluded.
- `box-popups-verified-final.json`:108 final states, add/direct/settings routes x nine menus x four widths. Heading, family, size, foreground/background colors, alignment, bulleted/numbered lists and Link are represented. All measured document and sampled local excess is0.
- `box-popups-comparison.json`:36 paired direct-editor states. Sampled fonts, child foreground/fill, backgrounds and ancestor backing are identical except the intended Insert button background and its label backing. Desktop sampled sizes unchanged. This direct-route pairing is distinguished from the three-route after-only matrix.
- `box-popup-geometry.json`:12 palette/picker/link states across four widths; no measured clipping, local/document overflow or interactive-control overlaps.
- `box-popup-durable-focus.json`:32 visible native keyboard states covering palette tile, saturation, hue, HEX, Accept, Cancel, Link URL and Insert across four widths.
- `box-list-final.json`:expanded numbered-list properties at four widths, document/sampled local excess0. `box-list-intermediate-before.json` records the intermediate settings390 overflow that was repaired before the final capture; it is not the final result.
- `box-fields-before.json` / `box-fields-after.json`:eight add/direct paired states. Main title/position/submit/cancel heights37.333 to48 on mobile/tablet; desktop heights37.333 and sampled geometry retained. Fonts/fills retained. Some direct-submit backgrounds differ with focus/hover state, so blanket background equality is not claimed.
- `box-advanced-before.json` / `box-advanced-final.json` retain picker evidence; no blanket paired node-identity claim is made for those separate captures.

The final link and palette screenshots at all four widths were visually inspected in the browser run. Picker and expanded-list390 screenshots were also inspected. Durable files in `z/outputs/`: `box-link-final320.png`, `box-link-final390.png`, `box-link-final768.png`, `box-link-final1440.png`, equivalent `box-palette-final*.png`, `box-picker-final390.png` and `box-list-final390.png`. These are scrolled viewport images, not full-page acceptance. The390 link screenshot was inspected again during reconciliation.

`box-popup-flow.json` records native390 palette Tab/Right/Return selection and Link URL entry, Tab focus on Insert, and Return insertion of the visible local QA link. Reload discarded the unsaved draft and restored Synthetic edited content. This popup run made no saved fixture-content change. Prior save/readback coverage is in the editor report, not inferred from insertion alone.

Excluded as final evidence: earlier `box-popups-before.json`, `box-popups-after.json`, `box-popups-final.json`, `box-popups-current-before.json` and intermediate click samples. The verified files above supersede them.

## Validation and cleanup limits

`box-popups-suite.txt` records clean Django check, no migrations and267 tests passing in102.860s against the final application draft. A temporary HEAD restoration for the clean paired reference was followed by restoration of the identical draft; the SHA256 above was checked again on2026-12-02. No repeat suite is claimed for this documentation-only reconciliation.

QA used only synthetic `.qa100e.sqlite3`, locmem email and127.0.0.1:8017. On2026-12-02 there is no listener on8017. The former IAB browser2/tab29 is no longer available and browser inventory is empty. A fresh logout/close/viewport-reset could therefore not be observed; it is explicitly not claimed. No unrelated browser or process was closed. If the former browser session reappears, complete its local logout/close/reset before reuse.

## U06 scope decision

The original U06 requirements in phase102t are editor fields/actions, long content, validation, resulting synthetic box, and delete confirmation/cancel across add/direct/settings routes. The recorded core requirements are now accepted for the named synthetic fixtures by combining:

1. Initialization and bound add/edit recovery, including full-side ADD preservation and correction/save/readback, in the dated journey matrix (4a2b739/4bea6dd).
2. Long-title/content containment, entity-aware length validation, labels, save/reload and delete-confirmation Cancel in [settings evidence](box_settings_containment.md) (318ad64).
3. Full-capacity movement, explicit atomic save, offline retry/readback and drag cancellation in [layout evidence](box_layout_save_movement.md) (a6a7801).
4. Main-toolbar targets/focus, real editing and retained alignment/line-height after save in [editor evidence](box_editor_controls_persistence.md) (de44d00).
5. The popup and standalone-control evidence in this report.

This bounded U06 core decision does not accept arbitrary custom content, every viewport/browser, all timing races or multi-tab conflict resolution. The unobserved historical session cleanup remains recorded above. It does not close U07 post authoring or the37-design acceptance matrix. Next grouped work is U07 dashboard768 and direct post-authoring draft/save/reload/error flows.
