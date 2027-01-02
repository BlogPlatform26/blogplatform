## Current scope on 2027-01-01

Use the [37-design index](current_design_evidence.md) for comment input coverage and selected interaction evidence.

See [current priorities](current_acceptance_next.md) and [journey evidence](current_user_journey_matrix.md). Later dated results supersede the corresponding historical entries below. Keep all other requirements open.

## Historical reconciliation through fc0714a

See [current user journey matrix](current_user_journey_matrix.md) for explicit U01-U12 evidence and unmet gates. Zlatno desktop archive is closed by831a711 (zlatno_desktop_archive_surface.md); calendar/profile remain open. Notification list read-state/ownership is covered by f55b668, phone main-first and native mark-all/readback by fc0714a. Full U11 keyboard/long-content/tablet/desktop acceptance remains open. These entries supersede historical next-action statements below; no whole journey or design is newly accepted.

# Remaining acceptance scope after factory Default date verification

Support acceptance is now split by evidence rather than treated as one unchecked item. Phone targets/accessibility are closed in103x/d36ab7f. Server persistence/type/contact/invalid-input/mail-failure tests are closed in39ed9b2 (support_server_acceptance.md). Native browser success and database readback were established in1bcfe00 (support_browser_acceptance.md). That browser run exposed lost input after server validation; b29905c fixes it with a bound retry form, inline field errors and preserved category/message/contact. Native390 correction/resubmission and four-width retry layout are verified (support_retry_fix.md), with237 tests94.920s/check/migration green. Do not repeat these closed cases. Home tablet width is closed by d4fbcae (home_tablet_support_layout.md): fields246/352px at768/991, main feed full width and supporting columns50%, native field Tab sequence and pagination verified. Remaining support work: full keyboard traversal, tablet target heights, equivalent search support layout and additional rendered invalid-field combinations. Real SMTP delivery remains unverified; local message tests do not claim it.

The user explicitly reaffirmed full functionality as well as visual quality. Preserve all original functional requirements. Group remaining verification by complete user journeys, without repeating already closed layout fixes. Historical entries below retain their original scope; later evidence supersedes older open-item statements.

Phase103v moves legal main content before sidebar on phones: y402.521 to114.188, navigation targets21 to48px.12 paired states across three routes/four widths have doc/local0;768/1440 sampled geometry/styles identical. No sampled content/link overlaps; native navigation to all three documents.231 tests50.958s/check/migration green;390 viewport inspected. See phase103v_legal_phone.md. U12 support/validation, full keyboard and larger-screen link targets remain open.

Phase103u closes the reset-complete login target:37.333 to48px at320/390/768/1440, doc/local excess0, heading/paragraph unchanged, Enter to login verified.231 tests50.613s/check/migration green. Phone390 viewport inspected after screenshot recovery; scaled white canvas limits visual proof. Direct GET is not reset-success workflow evidence. Browser success/expiry and other U02-U12 scope remain open. See phase103u_reset_complete_target.md.

Phase103t adds server-only reset workflow evidence: in-memory email link, mismatch preserving password hash, successful reset and login, token reuse rejection, and expiration at61s with60s test timeout.231 tests64.047s/check/migration green. Tests-only; no app changes, persistent QA credentials or real email delivery. Browser success/expiry acceptance and complete-page login target remain open. See phase103t_reset_server_workflow.md.

Phase103s removes duplicate valid-reset password toggles and gives scoped confirmation fields/buttons and invalid retry48px height. Four paired widths320/390/768/1440 have two functional toggles and doc/group excess0; empty validation and safe retry verified.229 tests52.485s/check/migration green. Phone390 viewport captures inspected. No password/email mutation; success/expired-token workflows and reset-complete login target remain open. See phase103s_reset_controls.md.

Phase103r resolves admin-template precedence for public reset done/confirm/complete using unique blog/ paths. Twelve direct-GET result/invalid-token layouts320/390/768/1440 have doc/local0; retry and login links verified.228 tests63.212s/check/migration green. See phase103r_reset_result_pages.md. This does not prove successful mail/password workflow, valid-token or expired-token states. Retry/login37.333px target heights remain follow-up; U03 stays open.

Phase103q repairs U02 containing width, registration help/touch sizing and public password-reset template collision with Django admin. Twelve four-width final form states have doc0; registration768 fields54.677 to194.031px, help8 to14px, registration/reset controls48px. Wrong-login message and native required/email validation exercised; no account creation or mail. Sixteen sampled designed blog/detail controls identical to103p.226 tests64.337s/check/migration green. See phase103q_auth_forms.md. U02 server registration errors, full keyboard/contrast and successful workflows remain open; U03 reset result/token pages are not accepted by this change.

Phase103p closes factory Planine/Nebeski calendar-month and archive caption surfaces: actual #43566c/#475569 on opaque #f1f5fb, calculated6.889/6.926. Sixteen paired blog/detail states320/390/768/1440 retain sampled geometry/fonts; document and final caption local excess0. Safe30/45; phone390/desktop1440 viewport captures inspected;224 tests64.852s/check/migration green. Desktop colors intentionally changed. See phase103p_caption_surfaces.md. Weekdays/days, other photo zones, desktop targets, factoryDefault and U02-U12 remain open. This supersedes older open references to these factory captions only.

Phase103o closes standard factory Nebeski desktop body backing/ink: opaque #f1f5fb with actual #475569, calculated6.926:1. Eight paired states preserve sampled geometry; phone/tablet sampled styles identical. Desktop colors intentionally changed. See phase103o_nebeski_desktop_body.md; other photo zones/custom content remain.

Phase103n verifies the one-column dark_right/classic_right calendar branch:20 blog/detail states320/390/768/991/1440 have doc0 and no grid-cell intersections; safe phone day11 clicks reach264/271. No application changes or screenshot claim. See phase103n_one_column_calendar.md. Desktop targets and remaining ledger stay open.

Phase103m closes dark_right/classic_right dense calendar phone/tablet document overflow:24 paired states now doc0 with no grid-cell intersections, phone local scroll and full tablet week. Four sampled desktop states identical;224 tests48.849s/check/migration green. See phase103m_right_calendar_containment.md. One-column browser variant and desktop targets remain open.

Phase103k closes guest Lavande profile and factory desktop archive caption photo surfaces with #f5e6fa. Eight paired blog/detail widths retain sampled geometry/font/ink/local excess;doc0. Actual profile contrast8.257, secondary opacity0.8 composed4.987, desktop caption6.782. Safe109, inspected phone/desktop viewport captures,224 tests76.836s/check/migration green. See phase103k_lavande_profile_archive.md. Authenticated actions/custom content/palettes and other ledger work remain open.

Phase103j closes factory Jedro header and section-caption photo surfaces with independently guarded #2d1f18 backgrounds. Actual fills retained; calculated contrasts14.984/14.765, eight paired blog/detail widths retain sampled geometry/font/ink/local overflow, document excess0. Safe174, phone/desktop viewport screenshots inspected,224 tests79.639s/check/migration green. See phase103j_jedro_heading_surfaces.md. Custom palettes/authenticated actions/optional content and remaining photo zones/workflows remain open.

Phase103i adds opaque Jedro subtitle/profile panel #fff7e9 and date #2d1f18. Actual child contrasts17.692/7.586(profile link)/11.018(date). Eight blog/detail states320/390/768/1440 retain sampled rectangles/font/ink,doc0; backgrounds intentionally change on desktop too. Safe174,223 tests61.059s/check/migration green. See phase103i_jedro_supporting_text_surfaces.md. Header and section captions remain photo-dependent; authenticated profile actions remain unverified.

Phase103h adds normal-gradient screenshots (phone320/desktop1440 visually inspected; four captures). Raster dimensions differ from viewport overrides, so no 1:1 pixel contrast claim. Native hover has no documented action in current browser API and remains open, alongside rendered-pixel contrast and all other ledger items. See phase103h_gradient_visual_followup.md. No application changes.

Phase103g closes the empty-owner browser check using synthetic owner2673/post229: login, four widths320/390/768/1440 with empty following, zero document/sampled local overflow and sampled nonoverlap; safe all-feed shows own post, return is empty, logout verified. No application changes or new full-suite run. See phase103g_empty_owner_browser.md and measurements. Latest entries supersede historical open/next statements below. Gradient native-hover/pixel evidence and remaining ledger stay open.

Phase103f closes desktop secondary-author horizontal clipping: local excess1044 to0 at1440 by anywhere wrapping, retaining two-line ellipsis and six columns. Desktop card height intentionally grows16.896px; phone/tablet sampled rectangles and all sampled ink unchanged. Four paired widths, safe227,223 tests49.363s. See phase103f_desktop_author_wrapping.md. Full-name preview is still clamped; empty-owner browser and gradient hover/pixel remain open.

Phase103e normalizes anonymous following to the existing featured default, avoiding all-post results under a personal heading. Four guest states and four direct featured controls match sampled filters/title rectangles; four logged-in reader states retain following behavior.223 tests pass64.364s. Empty-owner is covered by server test only; browser owner login credential mismatch remains to resolve in synthetic fixtures. See phase103e_guest_following.md. Desktop author clamp, gradient hover/pixel evidence and broader acceptance remain open.

Phase103d darkens home title normal/hover gradient stops. Eight featured/all states retain title rectangles and doc0; normal actual backgroundImage verified. Calculated normal white contrast bound6.660, hover9.114; not rendered-pixel proof. Both screenshot APIs unavailable and native hover not exercised: these remain acceptance gaps. See phase103d_home_title_gradient.md. Desktop long-author clamp and empty following/owner remain next concrete U01 work.

Phase103c closes secondary featured date ink (actual #595959 on white,7.005) and tablet768-991.98 three-column card width/wrapping. Six paired widths retain phone/1440 sampled rectangles, tablet author local overflow0 and nonoverlap. See phase103c_featured_secondary_cards.md. Bright gradient titles and clamped long desktop author remain open, alongside empty following/owner and other acceptance work.

Phase103b closes discovery main-before-support keyboard/source order. Main column is rendered first in shared base; low-specificity visual left ordering preserves desktop and existing specific tablet rules. Eight native Tab checks reach first main filter after Registration. Home stable geometry and12 search/dark blog/detail states retain column rectangles. See phase103b_discovery_focus_order.md for transient measurement exclusions. U01 gradient contrast, empty following/owner and tablet secondary-card usability remain.

Phase103a closes inactive home/search filter ink: actual #595959 on white,7.005:1 at all four widths, eight before/after filter rectangle sets identical. Native Tab after Registration on phone focuses support radio before visually earlier results; keyboard order remains confirmed open, not accepted. See phase103a_discovery_filter_ink.md.

Phase102z closes missing default-post image requests in all three home fallback branches with a local decorative SVG. Four featured before/after widths and four all-post after controls load the asset with no document overflow. This intentionally restores image height where the broken image had collapsed; it does not claim identical card geometry or close route/contrast acceptance.

Phase102y adds populated featured/tag/user/post and logged-in following evidence. It closes long search-user name clipping, phone secondary featured card width and missing last-page previous navigation.20 guest before/after states plus4 following states,217 tests pass. See phase102y_populated_discovery.md for exact limits; contrast, empty following/owner distinctions, keyboard order, tablet usability and missing image fallback remain open.

Phase102x closes unbroken search query-summary clipping at320/390/768/1440 using actual text rectangles (document overflow was already0 before). Ordinary query controls retain measured geometry/fill. This does not close long result content, populated tags/featured, following-owner, keyboard order or contrast.

Phase102w closes phone visual support-before-results ordering for home/search:24 states,12 phone column nonoverlap checks, tablet/desktop sampled rectangles identical. Source/keyboard order remains a separate open workflow check. U01 following-owner, populated featured/tags, long text and composed contrast remain open. See phase102w_discovery_content_order.md.

Phase102v closes missing search post pagination and phone search-scope/home-pagination target sizing.24 guest states, query/scope-preserving next/previous and216 tests pass. U01 remains open for support ordering, following-owner, populated featured/tags, long text and composed contrast. See phase102v_search_pagination.md; do not repeat these closed navigation fixes.

All 37 design keys have a current series. This is coverage, not 37 accepted designs. The initial per-design series is finished; do not restart it. Phase102l (0f39587) closed the last recorded phone calendar positioning failures in Mjesecev/Asfaltni. Previously closed findings are reopened only with new evidence.

## Current work queue

| Order | Remaining work | Evidence and acceptance boundary |
| --- | --- | --- |
| 1 | Phone usability follow-ups | Sjene/Mjesecev/Asfaltni large phone gaps closed in102n. Dimni narrow comments closed in102o: text width76 to198px at320, tablet/desktop unchanged. These recorded usability items are closed; do not repeat them. |
| 2 | Photograph-dependent readability | Lavande factory header/calendar/guest profile/desktop archive are closed by102p/q and103k; Jedro standard guest text surfaces and factory headings/captions by102r/s and103i/j. Do not repeat these fixes. Remaining known groups: Vodopad/Planine/Nebeski/Iznad tablet/desktop weekday/day and month/arrow photo evidence (101k); exclude Planine/Nebeski month/archive captions closed103p and Nebeski body closed103o. Also Sumska/Polarna tablet/desktop photo labels (101q), Zlatno desktop archive (101u), and other photo-null entries in later series. Authenticated actions, optional content and custom palettes are not covered by the standard guest closures. Enumerate actual child text and backing for each candidate before changing it; null is an evidence gap, not a proven failure. Podvodna100r bounds are not rendered-pixel proof. |
| 3 | Outstanding target and dense-week evidence | Desktop calendar targets remain small in several series. Phase103l now measures24 populated-week states: dark/classic doc0; dark_right/classic_right confirmed calendar document overflow58–59px at768/820/991, despite seven44x44 nonoverlapping links. Phase103m repairs this containment on phone/tablet with24 paired states/doc0/no cell intersections and safe250/257. One-column containment/navigation verified in103n; desktop targets remain open. Use existing evidence to identify missing cases, then test only those cases;44px dimensions alone do not prove nonoverlap. |
| 4 | Full factory Default | True factory fixture2680 has no legacy JSON/UserBlogPreference (factory_default_baseline.md). Phone main-first/gaps closed693a9e3; dense calendar containment and long comments closed d454bd7 (default_populated_containment.md). Factory year contrast closed e09987d, eight paired date rectangles/fonts unchanged and238 tests pass (default_date_contrast.md). Full keyboard flow, gradient raster evidence and broader interactive acceptance remain open. Custom date guard branches have server proof, not comprehensive custom-palette browser acceptance. |
| 5 | User-facing routes and controls | Phase102t already reconciled75 with76–81 into12 route batches (U01–U12); do not repeat that inventory. U01 closures through103h are listed above, with native gradient hover/pixel and full-name preview limits retained. Continue the uncovered public/account/content/dashboard workflows from phase102t_user_route_acceptance.md. Staff-only admin stays separate. |
| 6 | Final acceptance matrix | Link each requirement to its latest proof and explicitly list unresolved cases. The working37 index is a retrieval index, not final acceptance. Close the goal only after required gaps above are resolved. |

Queue maintenance after103k: stale Lavande/Jedro open statements and the already-completed route-reconciliation instruction were removed from this current table. Historical entries below remain unchanged for provenance. This is documentation reconciliation, not a new browser pass.

The queue is finite by workstream, but routes are now grouped into12 explicit remaining batches in102t; photo cases still require enumeration from existing raw evidence. These are not a reliable time estimate. Do not infer a percentage or ETA from37-key coverage.

## Closed initial-series work

- Sumska/Polarna:101m–q title/comment/date ink, phone wrapping, dense calendars and phone archive/active labels.
- Zlatno/Neonski:101s–u phone wrapping, dense calendars and confirmed Zlatno like/archive ink.
- Lavande/Carobna:101v–w phone wrapping/calendars and Lavande factory archive.
- Kraljevska/Dimni:101y–z phone wrapping/calendars.
- Nebeska klasika/Ponocna:102b–c phone grid/calendars and Nebeska timestamp.
- Ruzicasti/Stara:102e–f phone calendars and Ruzicasti month/weekday ink.
- Staza/Jedro:102h phone intrinsic grid and dense calendar containment.
- Misticno/Sjene:102j phone calendar containment/position.
- Mjesecev/Asfaltni:102l phone calendar position.

Earlier Base/Simple/editorial/scenic fixes remain recorded below and in their phase documents. Closure is limited to the measured finding, not the whole design.

## Implementation gates

Use isolated fixtures and browser before/after at320/390/768/1440, actual text fill/backgrounds, local overflow and overlap checks, safe navigation, check/migration/full suite, and durable raw evidence for application changes. Restart the QA server after changing a cached template. Push only origin/design-refactor. Original repo/database/media/port8000 and main/merge/deploy remain untouched.

## Historical progression (superseded queue statements)

The entries below preserve provenance. Their old “next” lists and coverage counts are historical, not current instructions; the current queue above takes precedence.

Phase101e evidence correction: final contrast evidence must use actual -webkit-text-fill-color where present, not color alone. Reconcile prior passes where inherited fill differs. Iznad factory month/archive/arrow fill corrected and verified8.190:1.

Phase101f targeted actual-fill reconciliation covers152 states of19 keys; see phase101f_fill_reconciliation.md for remaining small date/weekday/header findings. Nebeski subtitle2.543 confirmed; Planine desktop actual5.009 still passes. This does not complete the broader matrix.

Phase101g/h close the confirmed Simple/Magazin and dark/classic/right comment-date contrasts. Phase101i closes observed dark/classic/right tablet column collisions at768–991.98; this is not a dense-week pass. Phase101j closes Nebeski factory subtitle actual fill (5.713:1) and extends factory phone body ink through tablet (7.490:1 at768). Desktop body photo contrast remains unproven. Weekday/archive findings and other photograph-dependent text from101f remain open. All four phases preserve measured geometry outside their stated scope; none is a complete theme pass.

Phase101k closes confirmed weekday labels in dark/classic/right and all Simple calendars at all four widths, plus phone weekday labels in Vodopad/Planine/Nebeski/Iznad and factory phone archive titles in Planine/Nebeski. Their tablet/desktop photographic labels remain unresolved. Next current series: Sumska svjetlost / Polarna svjetlost, then the remaining16; preserve the broader open scope above.

Phase101l adds current standard+dense audit for Sumska/Polarna:21/37 coverage, not passes. Confirmed severe factory-fill contrast and phone overflow/touch findings are open in phase101l_sumska_polarna_current_matrix.md. Remaining16 begin Zlatno polje/Neonski grad. Historical18-key list above is superseded for these two only.

Phase101m closes only Sumska factory title/subtitle/post-title actual fill on existing opaque surfaces. All other101l findings remain open; current coverage stays21/37.

Phase101n closes Polarna post-author/mobile comment actual ink and registration message plus Sumska/Polarna timestamps>=768. Phone dates unchanged. Next101l phone wrapping, dense calendar containment and tablet44px targets; archive/active-day and photo findings remain open.


Phase101o: Sumska/Polarna phone post-title and comment-word wrapping closed in16 standard states,8 explicit header overlap checks; tablet/desktop geometry and actual ink unchanged. Dense calendars/tablet targets and remaining archive/active-day contrast still open. See phase101o_sumska_polarna_phone_wrapping.md.

Phase101p: Sumska/Polarna dense phone calendars contained with7x44px and keyboard/day11 proof; tablet768-991.98 full columns and44px targets.40 states/doc0; desktop static geometry unchanged. Archive/active-day contrast and desktop targets remain open. See phase101p_sumska_polarna_calendar.md.

Phase101q closes Sumska/Polarna factory phone archive and Polarna active/today contrast with32 measured states, unchanged geometry. Tablet/desktop photo labels remain open. Next: Zlatno polje/Neonski grad;21/37 coverage is not a pass count.

Phase101r adds current standard/dense Zlatno polje/Neonski grad32 states.23/37 covered, not passes. Confirmed phone title/densecalendar overflow, tablet calendar overlap and Zlatno like/archive contrast; see phase101r_zlatno_neonski_current_matrix.md. Application unchanged.14 special-theme series remain.

Phase101s: Zlatno/Neonski phone title/comment wrapping closed in32 standard/dense states; tablet/desktop geometry and actualfill unchanged. Dense calendar containment/tablet overlap and Zlatno like/archive contrast remain101r priorities.


## Phase101t calendar update
Zlatno/Neonski dense phone containment and tablet capacity closed:40 states,7x44px,16 tablet nonoverlap checks,desktop rectangles unchanged,safe day11 posts101/108 and keyboard40,214 tests64.398s. Remaining Zlatno like/archive contrast,photo zones,desktop targets and14 themes remain open.


## Phase101u ink update
Zlatno like actual button/icon11.808 all widths; factory archive<=991.98 opaque11.808,desktop photo archive unresolved. Eight before/after states geometry unchanged/doc0; next Polje lavande/Carobna ljubicasta current matrices.


## Phase101v current coverage and layout
Polje lavande/Carobna ljubicasta standard+dense series completed;phone title/comment and local calendar containment fixed,Lavande tablet full columns,Carobna tablet today scale reset.40 after states doc/local0,7x44 targets,16 tablet nonoverlap,desktop rectangles unchanged. Coverage25/37 is not passes. Lavande archive4.396 remains open;photo zones/desktop targets remain. Next12 themes begin Kraljevska pozornica/Dimni akordi.


## Phase101w archive
Lavande factory archive<=991.98 actual9.576 on opaque local surface,8 states geometry unchanged/doc0. Desktop archive/photo header/title/subtitle and calendar photo labels remain unverified; screenshot101w makes header follow-up explicit. Coverage unchanged25/37,not passes.


## Phase101x current audit
Kraljevska/Dimni32 standard+dense states saved;application unchanged. Phone title/comment failures,Kraljevska clipped dense grid,Dimni320 calendar x=-7.667/doc+8 need fixes. Tablet dense targets already44px;preserve fitting layouts. Coverage27/37 not passes;10 themes remain from Nebeska klasika/Ponocna elegancija.


## Phase101y phone wrapping
Kraljevska/Dimni phone title/comment overflow closed32states. Calendar containment/negative position remain open;Dimni narrow comment content warrants usability follow-up. Tablet/desktop static geometry unchanged except real today18->19 calendar state.


## Phase101z calendars
Kraljevska/Dimni phone containment and negative calendar position closed40states;7x44 targets,doc/grid0,16tablet nonoverlap,desktop rectangles unchanged101y,safe133/140 and keyboard40. Dimni narrow comment usability and photo/desktop issues remain.


## Phase102a current matrix
Nebeska klasika/Ponocna elegancija32 standard/dense states; application unchanged. Standard320 document overflow6/34; dense phone44px day targets overlap despite doc0. Tablet768 fits seven44px days. Nebeska timestamps4.467 at768/1440. See phase102a_nebeska_ponocna_matrix.md and raw. Coverage29/37 is not passes;8 special themes remain.


## Phase102b mobile containment
Nebeska/Ponocna phone intrinsic grid width and overlapping dense calendar targets fixed;32 states doc0,tablet/desktop measured rectangles and ink unchanged. Seven44px days now separated by6px with local keyboard scroll. Timestamp4.467 remains open.

## Phase102c timestamp
Nebeska timestamp actual contrast7.875 at768/1440,phone6.050 unchanged; eight blog/detail states geometry unchanged. See phase102c_nebeska_comment_time.md. Next eight themes begin Ruzicasti vrt/Stara aleja; other open verification scope unchanged.

## Phase102d current matrix
Ruzicasti/Stara32states doc0 but dense320 calendar targets overlap;390 grid edges overflow. Tablet768 seven44px fit. Ruzicasti month3.359 andweekday2.948 actual normal text fail. Coverage31/37 is not passes;6special themes remain. See phase102d_ruzicasti_stara_matrix.md.

## Phase102e phone calendars
Ruzicasti/Stara local scroll7x44 with6px separation closes phone target overlap and edge overflow;32states doc0,tablet/desktop geometry and actual ink unchanged. Keyboard40 both,safe165/172. Month/weekday contrast remains next. Screenshot APIs unavailable; DOM/interaction evidence only.

## Phase102f calendar labels
Ruzicasti month/weekday actual ink6.236 across320/390/768/1440; eight states geometry unchanged. Next six special themes begin Staza prema vrhovima/Jedro u suton; broader open scope unchanged.


## Phase102g current audit

Staza/Jedro current 32-state standard/dense series recorded. Staza320 intrinsic grid produces59px document overflow; both dense phone calendars overlap44px targets. Tablet768 seven44px days fit. See phase102g_staza_jedro_matrix.md and raw bundle. Photo readability remains unresolved (Jedro screenshot visibly weak over photograph). Coverage33/37 is not a pass count. Remaining initial series: Misticno jezero, Sjene ulice, Mjesecev ples, Asfaltni plamen. Application unchanged.


## Phase102h

Staza/Jedro phone intrinsic sizing and dense calendar overlap closed:32 states, doc/grid0,44px targets50px apart, tablet/desktop sampled rectangles and actual ink unchanged102g. Safe173/174/181/188, native Right40 both.214tests46.558s. Photo readability remains open including Jedro calendar/profile visible in screenshot. Four initial theme series remain;33/37 coverage is not a pass count.


## Phase102i

Misticno/Sjene32-state audit completed. Misticno phone dense days overlap (44px target/35.62px starts); Sjene calendar is negatively positioned at320/390. Tablet dense weeks fit; preserve. Coverage35/37 is not passes; Mjesecev ples/Asfaltni plamen initial series remain. See phase102i_misticno_sjene_matrix.md and raw evidence.


## Phase102j

Misticno/Sjene phone calendar overlap/position closed:32 final states doc/grid0,44px days with6px gaps, tablet/desktop sampled geometry and actual ink unchanged102i.214tests94.641s. Safe189/190/197/204 and Right40 both. Existing Sjene header spacing remains follow-up; no whole-theme pass. Next initial series Mjesecev ples/Asfaltni plamen.


## Phase102k

Mjesecev/Asfaltni32-state audit recorded. Both320 calendarx=-7.67/doc8;390x=-0.67. Tablet dense weeks fit. Safe205/206/213/220. All37 current series covered, not37 passes: confirmed calendar repair and broader recorded work remain. See phase102k_mjesecev_asfaltni_matrix.md.


## Phase102l

Mjesecev/Asfaltni phonecalendar position closed:32statesdoc/grid0,tablet/desktoprects/ink unchanged102k,safe205/206/213/220,Right40both,214tests57.049s. All37 current series covered is not acceptance. Broader photo/desktop-target/Default/user-page/usability work remains.

2026-11-27 U06 reconciliation: recorded box layout reorder/swap/drag-cancel and atomic save/offline retry/readback are closed in box_layout_save_movement.md (266tests84.741s; four-width paired evidence). Editor toolbar/features/targets/numerical focus remain open. This supersedes historical next-layout statements without accepting all U06 or the full37/U01-U12 objective.


2026-11-27 editor update: main box-toolbar targets/focus and heading alignment/spacing persistence are closed in box_editor_controls_persistence.md (267tests59.783s;12 paired states). NEXT U06 dropdown/palette/link-dialog controls and standalone add/direct main-field/submit targets, then remaining full matrix. Preserve desktop normal toolbar geometry; do not repeat closed movement, draft recovery or primary toolbar repair. All37/U01-U12 remains incomplete.


## U06 core reconciliation (2026-12-02)

[Box popup controls](box_popup_controls.md) closes recorded popup/standalone control targets, focus and containment:36 paired direct states and108 final add/direct/settings states across320/390/768/1440, document/sampled local excess0;12 geometry states without measured clipping/overlap;32 native visible-focus states. Insert contrast3.153 to6.907. Intentional desktop focus/green change, sampled popup sizes retained. Existing final267tests102.860/check/no migrations applies to the unchanged CSS SHA256 in that report. Combined with earlier recovery, long-content, movement and editor save/readback evidence, U06 core is accepted for recorded fixtures, alongside U11; the other ten journeys and full37-design matrix remain open. No8017 listener; previous IAB session unavailable, so fresh logout/reset is not claimed. NEXT U07 grouped dashboard768, draft/autosave/save/reload/errors and editor workflow. Do not repeat accepted U06 components.


## U07 recovery and edit containment (2026-12-02)

[Draft recovery and mobile edit containment](post_draft_recovery_containment.md) closes dashboard invalid-edit lost input, autosaved-draft retry identity and phone edit-options overflow147/77px at320/390. Eight paired new/edit states at320/390/768/1440 preserve sampled fonts/ink/fill/backing; new rectangles and edit768/1440 unchanged within0.1px, final doc/local0. Native390 invalid/correction/save/readback,768 save via Tab/Enter and four status destinations verified. Nine added tests; final276tests64.763/checkclean/no migrations. No intentional desktop styling change; recovery behavior changes at all widths. Synthetic posts280/281 removed with guards, logout/close/reset verified, browser2 tabs empty, own8017 stopped. NEXT grouped U07 editor features/save/readback, controls/targets/contrast/focus, local recovery/autosave and remaining list filters. Endpoint autosave tests do not establish browser timer/cross-tab acceptance. U07 and other nine partial journeys remain open; U06/U11 core and prior37-design bounded closures are not repeated.


## U07 local draft isolation (2026-12-03)

[Local draft account isolation](post_local_draft_isolation.md) closes reproduced cross-account restoration and shared clear-flag interference. Actual390 account switches/reloads and navigation-save preserve each author's own text; heading3/bold/center/line-height2 server readback recorded. Four paired320/390/768/1440 states,105 nodes each: fonts/ink/fill/backing/rectangles unchanged within0.1px; doc/local0, four inspected scrolled screenshots. No intentional desktop styling change; recovery isolation applies at all widths and unowned legacy data is left stored but ignored. Five Node tests pass (3 failed before),276 Django tests72.086/checkclean/no migrations. Synthetic users2683/2684 and posts282-285 removed with guards; original2673 unchanged; logout/close/reset/own-server stop verified. NEXT grouped U07 controls/targets/contrast/focus, remaining feature and list-filter/title-link behavior; timer/cross-tab/network-failure cases remain unaccepted. Do not repeat this bounded isolation or earlier invalid-form/containment repair. Full37/U01-U12 remains active; U06/U11 core accepted, other10partial.


## U07 regular list containment and filters (2026-12-04)

[Post-list containment and filters](post_list_containment_filters.md) closes reproduced long-title document overflow1160/1090/697/160px at320/390/768/1440, now0 with sampled local0 and12 content/action pairs without intersection. Thirty paired nodes per width retain fonts/ink/fill/backing; filter geometry and768/1440 short rows unchanged. Intentional desktop long-title wrapping/action relocation and8px separation; phone actions stack. Twenty draft-filter states and390 Tab/Clear/long-title Enter verified; short-title pointer navigation works, long wrapped-title pointer interaction remains unaccepted.276tests99.269/checkclean/no migrations. Raw/four inspected viewport captures durable; synthetic2685/posts286-288/categories1-2/tag2 removed with guards, original2673 unchanged, logout/close/reset/own8017 stop verified. NEXT grouped U07 control targets/contrast/focus, remaining features and status-specific/trash interactions; do not repeat these draft filters or containment. Full37/U01-U12 remains active: U06/U11 core accepted, other10partial.


U07 next controls clarified (2026-12-04): retained actual-color samples give Clear contrast4.448582 on #f8f9fa, filter targets26px and row-action targets30.333px. Repair these as a grouped list-control pass with fresh paired layouts and settled focus. Recorded field text15.426285, normal Uredi4.500783 and normal trash-action4.527517 need no normal-color repair. Focus samples include transitions and are not settled numerical acceptance. See post_list_containment_filters.md and z/work/u07-list-control-audit.json. Evidence analysis only; application unchanged; full scope remains active.

U07 video audit (2026-12-05): see [video workflow audit](post_video_workflow_audit.md). Four authoring route families preserve invalid input and pass corrected video save/readback/removal in isolated server probes (2 tests,1.096s). Reproduced defects: dashboard combined title/video errors omit the video message; three forms lack video label association; all four reference missing id_video_url_error. No application change or browser/viewport acceptance in this audit. Existing list-control draft awaits visual completion. Next browser baseline and grouped video label/error repair plus iframe containment/focus; preserve full37/U01-U12 and accepted U06/U11 core.

U07 video local-recovery follow-up (2026-12-05): post_video_workflow_audit.md now records video-only draft loss in actual JavaScript executed with form/storage adapters. Six probes give4 pass/2 fail; an unapplied one-statement candidate gives6 pass in memory. Video alongside text, account isolation, bound retry and removal pass. Candidate z/work/u07-video-draft-candidate.patch remains outside application files pending browser baseline/native reload/required-field checks and full original verification gate. Include this with grouped video label/error repair; no new journey acceptance.

U07 prepared video-field candidate (2026-12-06): post_video_workflow_audit.md records an unapplied patch for three templates/four forms. Explicit label/error-association assertions fail on all four original route subcases and pass with in-memory candidate templates (2 tests,2.323s); correction/save/readback/removal retained. z/work/u07-video-form-candidate.patch passes git apply --check, application unchanged. Pair with prior video-only recovery candidate after QA browser baseline and complete original verification gates; no new journey acceptance.

U07 video status server follow-up (2026-12-06): post_video_workflow_audit.md records3tests3.103s pass for dashboard/direct scheduled video creation, trash/restore, explicit draft save/readback, past-date retry preservation and other-author guards. Same ID/video/body/category/tag retained; restore retains timestamp until explicitly cleared. In-memory test DB destroyed; no app change or browser acceptance. Do not repeat these server cases; native status controls, confirmations and four-width video/list verification remain open.


U07 list-control closure (2026-12-11): [post-list evidence](post_list_containment_filters.md) now records mobile/tablet48px controls, Clear contrast7.756631, opaque focus8.881809/9.362418 and unchanged1440 geometry. Four paired widths plus inspected native320/390/768/1440 viewport captures;390 search/Tab/Clear Enter and wrapped-title pointer edit/Back verified.276tests85.979/checkclean/no migrations reused for identical template. Guarded2686/posts289-290 cleanup, original2673 unchanged, logout/reset/close/own-server stop verified. Intentional desktop Clear color/focus change only. NEXT grouped video label/error and video-only recovery candidates, native status/editor cases; tablet year option/arrow clearance and broader full37/U01-U12 remain open. No repeat of this bounded list-control repair.
U07 video field/recovery repair (2026-12-11): [video audit](post_video_workflow_audit.md) records applied labels/error associations in four authoring forms and preservation of video-only local drafts. Sixteen normal paired states at320/390/768/1440 have unchanged sampled fonts/colors/backings/rectangles, document0; populated URL inputs retain ordinary internal text scrolling. Four inspected invalid viewport screenshots and390 reload/required-title block/retry/correction/readback/removal verified.277tests117.615,7Node tests/checkclean/no migrations. Guarded2687/posts291-292 cleanup and logout/reset/close/own-server stop verified. Full node arrays were lost on runtime inactivity reset; emitted comparison results are transcribed in durable JSON, screenshots remain in tool output. Normal desktop layout unchanged; error visibility/label behavior/local recovery intentionally improve all widths. NEXT iframe containment/focus, editor targets/focus, native status/trash/cancel and remaining full matrix. No full U07/all37 acceptance.

U07 editor controls (2026-12-12) - [paired measurements and scope](post_editor_control_targets.md). Four authoring forms at 320/390/768/1440 now have 48 px mobile and tablet targets including the comments label. Standalone edit panel overflow at 768 and 1440 fell from 166 and 133 px to zero. Desktop categories narrow intentionally and focus improves across widths. Sampled desktop control rectangles are unchanged. Keyboard draft save and readback passed at 390. All 277 tests passed. U07 remains partial. Next check video iframe fit and focus, populated categories, toolbar, native status and cancel paths and remaining autosave cases.

U07 reader video (2026-12-12) - [Default blog and detail evidence](post_video_workflow_audit.md). Eight pairs at 320/390/768/1440 confirm a 200 px minimum player height on phones, stable tablet and desktop geometry and visible player focus including desktop. Seven Tab stops in both directions and 390 play/pause verified. Normal guest like/comment contrast 5.782 to 1. Guarded QA cleanup and 278 tests passed. Next cover populated categories, editor tools, native status/cancel flows and remaining autosave cases. Additional left calendar column overflow below 320 remains open. U07 and full design acceptance remain partial.

U07 populated categories (2026-12-12) - [Category controls and validation](post_category_controls.md). Six options including a 100-character name, four forms and 16 pairs at 320/390/768/1440. Both dashboard panels went from 529/494/305/460 px local excess to zero. Mobile and tablet radio labels reach 48 px. Desktop long-name wrapping, conditional select preview and border contrast changes are intentional. Verified two-way draft readback at 390 and dashboard category validation in Django. All 279 tests passed. U07 remains partial. Next check CKEditor tools, native published/scheduled/trash/cancel flows and remaining autosave. Tablet year selector clearance and the rest of the matrix remain open.

U07 post editor toolbar (2026-12-12) - [Main controls, keyboard and line spacing](post_editor_toolbar.md). In 16 paired states the 264 mobile and tablet controls meet 48 px and all 88 desktop rectangles match. Focus intentionally improves on all widths. Mobile and tablet toolbars scroll with the page to keep the first line visible. Saved line spacing now reads back and survives Undo. Verified 280 Django and 10 Node tests. U07 remains partial. Continue with editor menus, color, link and list tools, native status and cancel flows, remaining autosave and the rest of the matrix.

U07 post editor menus (2026-12-12) - [Popup and keyboard checks](post_editor_popups.md). In 40 pairs at 320/390/768/1440, all 183 phone and tablet controls reached 48 px and all 61 desktop controls kept their sizes. Desktop changes intentionally reveal clipped colors while menus are open and improve focus and Insert contrast. Confirmed 48 more states on the other forms and fixed collapsed menus at 568 by 320. U07 remains partial. Continue with mixed selections, longer content, advanced formatting persistence, status and cancel paths, remaining autosave and the wider matrix.

### 2026-12-12 U07 dashboard status and trash

[Post status and trash](post_trash_status.md) covers immediate publication, schedule readback, move cancellation and filtered bulk and individual restore at 390. Paired 320/390/768/1440 checks cover long trash titles, targets, contrast and year clearance. Desktop wrapping, labels, focus and colors changed intentionally. Timed execution, permanent deletion and standalone confirmation remain unverified. Continue U07 with long content, mixed selections, advanced formatting persistence and remaining autosave cases. The full 37-design and U01-U12 goal stays open.

2026-12-12 U07 [Mixed line spacing and long draft](post_mixed_spacing.md). Eight edit pairs retained dimensions across all four widths. Mixed selection, Undo/Redo and two-way draft save sampled at 390. Next fix lost Roman list numbering on save, check final caret clearance and continue autosave and the wider matrix.

2026-12-13 U07 [List formatting](post_list_markers.md). Confirmed manual draft saves in both editors, four-width readback, server autosave and error preservation. No repeat needed. Check end-of-text caret visibility and distinguish local recovery from server autosave. The wider matrix remains active.

2026-12-13 [U05 reader actions and U07 follow-up](reader_comment_actions.md). Default reader like wording, comment keyboard access, cancel, validation and contrast fixed. Follow and unfollow confirmed. No document or local overflow in final samples at 320/390/768/1440. Desktop detail sizes preserved, active label width, correction form, contrast and focus changed intentionally. U07 settled caret and local draft reload verified at 390. Next group covers U05 restriction, blocking, polls and quizzes. The wider 37-design and U01-U12 matrix remains open.

2026-12-13 [U05 votes and account controls](reader_votes_and_restrictions.md). Long poll and quiz options and results fit at 320/390/768/1440. Confirmed reader submissions and guest prompts, restriction and block removal, and consistent blocking on direct post links. Preserve these samples. Continue with U08 account and statistics, then remaining role, design and journey checks across the full 37-design and U01-U12 matrix.

2026-12-13 [U08 statistics and security](statistics_export_account.md). Empty and long-title layouts, keyboard table scroll, personal ZIP, deactivation cancel and deletion information return covered on the documented samples. The deletion handler was missing. No deletion workflow added. Continue with the smaller settings tab and form controls, then remaining U09 and wider journey and design checks.

2026-12-13 [U08 and U09 controls and saved choices](preference_controls_and_music.md). Five preference panels, native design picker, long music metadata, switch validation, mute and readback covered on the documented samples. Continue with live editor save, validation and reload and U10 account forms. Preserve prior preview geometry and the full remaining design and journey scope.

2026-12-13 [U09 editor and U10 profile readback](editor_profile_readback.md). Four widths, synthetic save and retry, password layout only. Continue with U02 and U03 account entry and recovery, retaining the open design and interaction checks.

2026-12-14 [U02 registration and U03 account recovery](registration_activation_recovery.md). Registration retry, activation resend, activation to onboarding, invalid link layouts, reset expiry, mismatch, success, reuse rejection and login covered on a synthetic account. Continue with pending email confirmation and reactivation. Other journey and design checks remain open.

2026-12-14 [U03 and U10 pending email and reactivation](account_mail_confirmation.md). Public and dashboard resend actions fit at 320/390/768/1440. Server tests cover change confirmation, expiry, resend, reactivation and failure. Continue with remaining authentication and discovery checks, keeping native interactions separate from template measurements. The full 37-design and U01-U12 scope remains open.

2026-12-14 [U02 login and reset request](registration_activation_recovery.md#login-and-reset-request-follow-up). Single alert, linked email errors, contrast and reachability checked on four widths. Continue U01 discovery and pending native interactions within the full design and journey matrix.

2026-12-16 [U01 discovery cards](featured_card_readability.md). Verified full secondary names, separate post times, date contrast and paging at 320/390/768/1440. Continue with hover, premium contrast and navigation by role. The full 37-design and U01-U12 matrix remains open.

2026-12-16 [U01 filter navigation](discovery_filter_navigation.md). Combined category and tag layout verified on four widths. Django requests cover guest, reader and empty owner destinations. Native keyboard and hover, premium contrast and the remaining 37-design and U01-U12 checks stay open.

2026-12-16 [U05 photo comment fields and restricted likes](photo_comment_fields_and_likes.md). Dimni and Kraljevska reader and owner states paired at four widths. Shared focus checked on both and Default. Continue with other dark-theme restricted labels and comment forms, native focus and desktop targets within the full 37-design and U01-U12 matrix.

2026-12-16 [U05 night-theme comment fields](night_comment_fields.md). Seven reader fields and the Neon and Polar like states checked on four widths. Verify native focus scrolling on Svemirski at 768. Other themes, desktop targets and remaining 37-design and U01-U12 checks stay open.

2026-12-16 [U05 reader Tab follow-up](night_comment_fields.md#reader-tab-follow-up). Confirmed and fixed partial field visibility on Svemirski at 768. Seven designs paired at four widths. Svemirski Tab and Shift+Tab between field and submit passed. Device keyboards, other themes, desktop targets and remaining 37-design and U01-U12 checks stay open.

2026-12-16 [U05 inline editing](inline_comment_card_width.md). Nine designs paired across four widths. Five gained 54 px of editing width at 320 and 390. Three gained opaque fields including desktop. Other themes, custom settings, desktop targets and remaining 37-design and U01-U12 checks stay open.

2026-12-17 [U10 password change](editor_profile_readback.md#password-change-in-the-browser). Linked error messages and confirmation help. Both invalid states matched at four widths and a corrected submission succeeded. Other profile variants and the remaining U01-U12 and design checks stay open.

2026-12-17 [U05 photo comments and likes](photo_comment_contrast.md). Six opaque fields, two evening action panels, Staza editing and Jedro primary labels verified across four widths. Other theme differences, pointer states, desktop targets and remaining 37-design and U01-U12 checks stay open.

2026-12-17 [U05 twelve catalog designs](photo_comment_contrast.md#twelve-catalog-designs). Comment hints, focused text, active and inactive likes, restricted counts and notices measured. Two tablet forms widened. Remaining core themes, pointer states, custom colors, desktop targets and wider U01-U12 checks stay open.

2026-12-17 [U05 eleven core designs](core_comment_contrast.md). Dark text and restricted likes, Classic hints, Studio profile containment and four narrow composers verified at four widths. Pointer states, custom colors, desktop targets and the broader U01-U12 and 37-design matrix remain open.

2026-12-17 [Account keyboard checks](account_keyboard.md). U02 core form requirements covered for the recorded fixtures. U03 deactivated-account recovery, resend and email change verified through the browser. U10 edit focus strengthened. Remaining browser expiry and account variants, U01 discovery, the other route checks and the full design matrix stay open.

2026-12-17 [U03 expiry and account notices](account_expiry.md). Expired signup, reactivation and email change verified with fresh-link recovery and synthetic cancellation of pending deletion. The core U03 fixtures are covered. Continue U01 discovery, remaining journeys and the full 37-design matrix.

2026-12-20 [U01 guest discovery](discovery_search_keyboard.md). Search field and submit stay together on six widths. Escape restores focus. Guest search scopes and featured tag clearing covered at four widths. Premium CSS contrast bounded. Continue signed-in navigation, pointer states and remaining 37-design and U01-U12 checks.

2026-12-20 [U01 signed-in discovery and shared header](signed_discovery_header.md). Core discovery fixtures covered. Both headers expose the unread count and have 48 px bell targets through tablet. Dashboard search restores keyboard focus. Remaining work includes U04 custom content, U05 pointer and custom colors, U07 editor and recovery, U08-U10 variants, U12 and outstanding design checks.

2026-12-20 [U07 and U05 deletion confirmations](post_delete_confirmation.md). Long titles and comments wrap on four widths. Cancel returns to the matching post list, public post or comment. Continue direct authoring, autosave timing, cross-tab and offline recovery, reader interaction states and outstanding U01-U12 and design checks.

2026-12-20 U07 [Recovery after failed saves](post_unconfirmed_draft_loss.md#verified-repair). Confirmed manual and link-triggered HTTP 503 recovery, immediate editing after Back, two tabs, video validation and a suppressed successful redirect. Next verify direct new and edit actions. Simultaneous writes, uploads, session loss, remaining reader interactions and wider U01-U12 and design checks stay open.

2026-12-20 U07 [Direct post actions and image safety](post_edit_images_actions.md). Draft, scheduled and immediate destinations, edit labels and mobile targets verified. Rejected edits and tag rollback preserve existing images. Editing with a missing stored file verified. Continue upload and replacement validation, session loss, simultaneous writes, remaining reader states and outstanding U01–U12 and 37-design checks.

2026-12-20 U07 [Gallery upload and retry](post_gallery_validation.md). Dashboard new and both edit forms reject invalid batches before persistence. Continue main image replacement, interrupted writes, session recovery, remaining reader states and the full U01–U12 and 37-design matrix.

2026-12-20 U07 [Main image replacement and interrupted writes](post_main_image_replacement.md). Both editors retain saved previews on rejection. Tested tag and gallery failures roll back rows and clean unreferenced uploads. Desktop gains the replacement control. Continue session loss, simultaneous writes, direct recovery, narrow height variability and remaining U01–U12 and design checks.

2026-12-20 U07 [Recovery after session expiry](post_session_recovery.md). All four editor returns and retries verified. The spacing selector resolves the transient height difference in settled measurements. Continue simultaneous writes and direct recovery beyond session expiry, remaining reader states and the full U01–U12 and 37-design matrix.

U07 [Conflicting post edits](post_edit_conflicts.md). Both editors protect the saved version. Direct submission recovery after HTTP 503 verified. Continue reader interactions and outstanding design and U01-U12 checks.

2026-12-21 U05 [Long words, mentions and focus](comment_word_focus.md). All 52 paired samples fit after the shared fix. Continue pointer states, custom palettes and desktop targets alongside the remaining U01–U12 and design checks.

2026-12-21 U05 [Wide touch controls and comment authors](wide_touch_comments.md). Studio names wrap, four factory gradients adjusted, 48 px controls in simulated touch CSS. At 1024 the Default detail and Dark list calendar and archive intrude about 35 px into posts. Check intermediate widths and related layout variants next. Remaining design and journey checks stay open.

2026-12-21 [Calendar and archive clearance](calendar_column_clearance.md). Fixed the 1024 px finding on Default, Dark and Classic lists and details. Intentional column changes from 992 through 1329.98 px. No sidebar/post collisions in 126 paired samples after repair. Continue remaining reader pointer and custom states, simultaneous post creation and the remaining design and journey checks.

2026-12-21 U05 [Reader links and Default Plus dates](reader_links_and_dates.md). Larger fine-pointer links preserve row geometry. Default Plus comment times and factory post dates now match Default in the sampled wider layouts. Follow up faint post dates seen at 390 on Classic and Dark including Plus, Simple Pattern and Studio. Remaining pointer, custom palette, simultaneous creation and design and journey checks stay open.

2026-12-21 [Factory post dates and narrow titles](core_post_dates.md). Nine designs, 72 paired views and 16 long-title checks. Next address the distinct Simple Pattern and Simple Image calendar collision on 320 and 768, including the tablet sidebar. Keep the remaining design, U01-U12, pointer, customization and simultaneous creation work open.

2026-12-22 [Simple calendar and article order](simple_calendar_capacity.md). Simple Pattern and Simple Image calendar collisions fell from 12 to zero in 36 pairs. Article first through 991.98 px. Desktop calendar spacing changed at 992–1199.98 only. Follow up Image pagination and profile backing. Other designs, custom and pointer states and the remaining U01–U12 work stay open.

2026-12-22 [Simple profile, paging and empty notice](simple_reader_surfaces.md). The factory Image and Pattern profile and paging issue is resolved for the sampled states, including keyboard focus. 40 paired views, 359 Django and 19 Node tests. Continue simultaneous post creation, pointer and custom states and remaining design and U01–U12 checks.

2026-12-22 U07 [Repeated creation and saved version recovery](post_creation_replay.md). Six same-key concurrent pairs now create one post each. Three independent pairs still create two. Both new forms checked on four widths. Legacy unkeyed retries and non-SQLite concurrency remain outside this evidence. Continue remaining reader pointer and custom states, journey and design checks.

2026-12-22 U05 [Pointer and narrow comment actions](reader_pointer_actions.md). Six desktop hover targets and three narrow widths checked on Default and Studio detail, Dark and Simple Pattern list. Edit and Cancel returned focus in four fixtures. Continue custom palettes, remaining reader states and the design and U01–U12 matrix.

2026-12-26 U05 [Custom comment times](default_custom_comment_time.md). Default and Default Plus keep readable timestamps on saved palettes. 52 paired views, 364 Django and 20 Node tests. Continue reader controls over customized content backgrounds, other designs and the remaining U01–U12 journeys.

2026-12-26 U05 [Custom backgrounds for comments and likes](reader_custom_backgrounds.md). 96 pairs across four designs. Dark, gray and light custom samples and unchanged factory controls checked at four widths. Keyboard edit and cancel verified on dark detail. 366 Django and 20 Node tests passed. Continue remaining reader states, settings and the open design and U01-U12 checks.

2026-12-26 U04 [Public author headings, links and question fields](author_public_backings.md). 80 pairs over nine designs and two roles. Readable headings and question fields, four rows restored on affected layouts. 368 Django and 20 Node tests passed. Continue remaining pointer states, legal footer and signed-in navigation, settings and the open design and U01-U12 checks.

2026-12-26 U12 [Footer navigation](footer_navigation.md). Guest and signed-in destinations, focus and touch areas checked in 48 pairs with 12 local Enter destinations. 369 Django and 20 Node tests passed. Remaining support pointer and invalid states, settings and the open U01-U12 and design matrix stay in scope.

2026-12-26 U12 [Support validation and legal navigation](support_invalid_states.md). Representative core accepted. Invalid type now requires a deliberate choice on retry. Guest and reader checks include 32 pairs and actual hover and press on both forms. 371 Django and 20 Node tests passed. Continue U04 and U05 pointer and custom design checks, U07 through U10 and the outstanding design matrix.

2026-12-26 U04 [Question recovery and author controls](author_question_retry.md). Representative core accepted. Invalid questions retain the draft and show the linked error. Three phone and tablet controls now reach 48 px. 48 form pairs, 32 button pairs, 15 desktop pointer targets, 372 Django and 20 Node tests. Continue U05 reader states, U07 through U10 and the remaining design matrix.

2026-12-26 U05 [Custom body ink on factory surfaces](reader_custom_ink.md). Four Simple and Studio designs, 96 paired views. Continue other reader controls and palettes, U07 through U10 and the remaining design matrix.

2026-12-26 [U05 voting](reader_vote_contrast.md). 144 paired views and 32 owner keyboard paths. See [journey index](current_user_journey_matrix.md) for the separate U07, U09 and U10 evidence review. Prioritize U08 account settings and unavailable deletion confirmation, then the remaining design and interaction checks. Keep the full 37-design and U01-U12 scope open.

2026-12-26 U08 [Account retry and recovery](account_confirmation_retry.md). 24 pairs at four widths. The invalid field now gets focus and a linked message. Existing pending deletion cancellation and link reuse checked with a disposable user and local mail. 376 Django and 20 Node tests passed. A new deletion request still has no handler. Keep this gap separate from the verified return link and cancellation. Continue the remaining grouped design checks, including photographic today and pointer states, without repeating the Planine normal day or arrow work.

2026-12-26 [Today and keyboard visibility](photo_calendar_today.md). Eight photographic themes, 128 pairs, 32 keyboard paths, eight desktop hover and press checks. Corrected partial focus clipping at 390 px. Other day states, target sizes, Back focus, remaining designs and U08 request confirmation remain open. Retain the full 37-design and U01-U12 objective.

2026-12-27 [Calendar keyboard return](calendar_return_focus.md). Back from a post or day archive now restores the selected date and Tab continues to the next link. Twelve pairs on Planine and Default Right at 320, 390, 768 and 1440, plus five fast 390 repeats. Desktop focus and scroll clearance changed intentionally with unchanged grid geometry. Follow up Default Right local grid excess at 320, remaining day states and target sizing. Retain the full design and journey scope including the separate U08 deletion request gap.

2026-12-27 [Default Right calendar](default_right_calendar_fit.md). Closed the three-link overflow and the full linked week for both sidebar layouts. Twenty blog/detail pairs at 320, 390, 768, 991 and 1440. Document, card and grid excess now zero with local scrolling where needed. Desktop geometry retained, with a named region added to keyboard order. Desktop targets, other day and pointer states, remaining designs and U01-U12 checks including the separate U08 deletion request gap remain open.

2026-12-27 [Premium comment names](premium_comment_names.md). Eleven core themes and eight custom Simple/Studio cases, 76 paired views and 60 keyboard checks. Name and crown colors changed intentionally on desktop too. Inspect the post date on Studio's custom gray background and related Simple settings next. Keep other palette and pointer states, desktop targets, U08 and the full design and journey scope open.

2026-12-27 [Custom post dates](custom_post_dates.md). Simple Pattern, Image, Retro and Studio retained date geometry and backgrounds in 96 pairs. Default date text on custom surfaces gained contrast on desktop and mobile. Explicit date overrides remain unchanged. Follow up Studio sidebar counts, weekdays, days and archive on light outer surfaces with pale body text. Keep other palette and pointer states, desktop targets, U08 and the full design and journey scope open.

2026-12-27 [Studio calendar and outer colors](studio_calendar_outer.md). Sixty sidebar pairs and twenty title and empty-message pairs. Closed the Studio linked-week collisions, contrast and focus return for the recorded palettes. Desktop colors, focus and today size changed intentionally. Check Magazin's unwrapped grid next with a full linked week. The other seven special grids use separate scroll containers and still need grouped keyboard return and clipping checks. Keep remaining design states, desktop targets, touch and pointer checks and U01-U12 including U08 open.

2026-12-27 [Eight special calendars](special_calendar_week.md). Closed the full-week collisions, sampled contrast and keyboard return in 68 pairs and 32 return paths. Desktop colors and focus changed intentionally. Keep remaining photo archive headings, custom palettes, desktop targets, touch and pointer states and the full 37-design and U01-U12 scope open, including the separate U08 request gap.

2026-12-28 [Seven photo sidebars](photo_sidebar_contrast.md). Closed plain long box text, measured heading and profile contrast and sampled keyboard focus in 168 pairs and 56 paths. Desktop color and wrapping changes are intentional. Keep factory Default full keyboard and gradient evidence, other design states, embedded content, pointer and desktop targets and U01-U12 including the U08 request gap open.

2026-12-28 [Default guest traversal](factory_default_keyboard.md). All 472 Tab stops on the first blog and October archive pages and the published detail were reached at four widths. Enter, Back and onward focus verified for the monthly archive, day 29 and detail comments. Keep gradient raster contrast, other interactive states, desktop targets and the full 37-design and U01-U12 scope open including the U08 request gap.

2026-12-28 [Dense weeks in Dark, Classic and Simple Retro](dense_calendar_week.md). Closed document expansion, weekday misalignment and adjacent linked date overlap in 42 pairs. Twelve keyboard return paths passed. Fine desktop geometry retained, focus changes intentional. Eighteen simulated wide coarse pointer cases reached 44 px. Next check the remaining shared calendar target families on wider touch screens, then other pointer and custom content cases. Keep the 37-design and U01-U12 scope open including the separate U08 deletion request gap.

2026-12-28 [Wide touch calendars](wide_touch_calendar.md). Shared 44 px dates and arrows, 88 ordinary pairs, 44 simulated wide cases, 11 empty months and 44 arrow navigations. Fine desktop unchanged. Follow up lost horizontal position after a pointer return without changing keyboard focus. Other pointer states, physical touch, embedded content and the full 37-design and U01-U12 scope including U08 remain open.

2026-12-28 [Pointer return to a calendar date](calendar_pointer_return.md). All 24 click returns exposed the selected date, including 15 previously lost horizontal offsets. Eight keyboard returns preserved focus. No style changes. Continue grouped U05 reader actions and comment and like contrast in unverified custom and interactive states. Keep physical touch, embedded content, gradient evidence, U08 and the full 37-design and U01-U12 scope open.

2026-12-28 [Magazin reader contrast](magazine_reader_contrast.md). Verified 60 pairs and 16 edit and cancel paths. Custom article, comment, premium name and field color changes intentionally include desktop. No sampled geometry changes. Continue grouped reader hover and focus states, restricted or expanded content and embedded content. Keep physical touch, gradient evidence, U08 and the wider 37-design and U01-U12 matrix open.

2026-12-28 [Opening a long comment thread](expanded_comment_targets.md). Verified 32 paired expansion paths including 28 restricted cases, 48 px targets through 768 and intentional compact 24 px targets on 1440 fine pointers. Eight desktop hover samples passed. Keep unmeasured photo and gradient surfaces including the Ponoćna restriction notice, embedded content, physical touch, U08 and the rest of the 37-design and U01-U12 matrix open.

2026-12-28 [Ponoćna restriction notice](midnight_notice_contrast.md). Eight browser states and a 4.704 calculated factory contrast lower bound. Keep other gradients, embedded content, physical touch, U08 and the full 37-design and U01-U12 matrix open.

2026-12-28 [Published rich content](published_content_layout.md). Verified 48 paired blog and detail pages with 96 article or box samples. Document overflow dropped from 28 pages to zero. Wide tables scroll locally, oversized images fit and long code wraps, intentionally including desktop. Small table dimensions matched. Keep other embedded content, gradients, physical touch, U08 and outstanding 37-design and U01-U12 checks open.

2026-12-28 [U08 security lists](security_list_actions.md). All 36 measured actions identify the account. Sixteen pairs preserved geometry and colors. Verified 20 focus stops per build and two phone dismissals. Keep the deletion request gap separate. Continue the video frame overlap found on ten designs, other embedded and interactive states, gradient and physical touch evidence and remaining 37-design and U01-U12 checks.

2026-12-28 [Video and reactions](video_frame_reactions.md). Closed 60 overlaps across ten designs in 136 paired views. Desktop iframe height corrected inside unchanged wrappers. Verified 22 fallback keyboard paths and ten tablet comment jumps. Provider internals remain untested. Continue ordinary article link contrast on the sampled photo surfaces, other custom and interactive reader states, gradients, physical touch, the U08 request gap and remaining 37-design and U01-U12 checks.

2026-12-28 [Article link baseline](article_link_baseline.md). In 88 factory views, Polarna svjetlost, Iznad oblaka and Simple Pattern had insufficient article link contrast. Repair these separately from video controls, including shared Simple variants and custom palette checks. Keep other interaction states, gradient and physical touch evidence, U08 and the full 37-design and U01-U12 matrix open.

2026-12-29 [Article links and custom reading surfaces](article_link_contrast.md). Closed the measured article link failures in Iznad oblaka, Polarna svjetlost and three Simple variants. 120 pairs, 32 keyboard checks per build, eight desktop hovers and 397 Django tests passed. Desktop colors and focus changed intentionally. The separate Default date calculation bounds sRGB contrast, with raster evidence still open. Keep remaining photo and custom reader states, physical touch, U08 request gap and the wider 37-design and U01-U12 checks open.

2026-12-29 [Inline editor visibility and Stara aleja publication date](comment_edit_visibility_and_alley_date.md). Two clipped editor openings became zero across 64 pairs on eight designs. Verified 64 keyboard cancellations and a short phone viewport. Stara aleja factory date contrast is now 8.334 including desktop, with 32 custom comparisons unchanged. 398 Django and 31 Node tests passed. Keep other photo dates, remaining reader pointer and custom states, gradient and physical touch evidence, U08 request confirmation and outstanding 37-design and U01–U12 checks open.

2026-12-29 [Photo post titles and dates](photo_post_titles_and_dates.md). Across five themes and 280 paired views, 140 heading or document overflows fell to zero. Four factory dates and three title surfaces now have opaque backings including desktop. Verified 20 detail comment jumps and 400 Django tests. Keep other photo surfaces, reader interaction states and custom variants, gradient and physical touch evidence, the U08 request gap and remaining 37-design and U01-U12 checks open.

2026-12-29 [Photo reader actions](photo_reader_action_states.md). At fdd5415 seven signed-in factory design samples passed 140 keyboard stops and 35 desktop hovers across 56 list/detail layouts. Minimum text and icon contrast 6.789. No application changes. Keep remaining role and custom states, gradient and physical touch evidence, U08 request confirmation and the outstanding 37-design and U01-U12 checks open.

2026-12-29 [Empty photo threads](photo_comment_notices.md). Protected headings on four designs and notices on three, intentionally including desktop. Minimum contrast 6.223 on the new surfaces. Across 360 pairs all 192 custom cases and 72 comparison cases matched. Verified 390 keyboard jumps and 402 Django tests. Continue populated thread variants, remaining custom and pointer states, gradient and physical touch evidence, U08 request confirmation and outstanding 37-design and U01-U12 checks.

2026-12-29 [Populated photo comments](photo_populated_comments.md). Eight templates gained readable Premium names and crowns, including desktop. Evening mentions now exceed 11.7 contrast. Across 120 pairs sampled geometry and font sizes held, including 48 custom controls. Verified 108 keyboard stops per build and 8 px extra clearance on 320 mentions. 404 Django and 31 Node tests passed. Keep remaining pointer and custom states, gradient and physical touch evidence, the U08 request gap and remaining 37-design and U01-U12 checks open.

2026-12-29 [Settings menu and author errors](settings_menu_author_errors.md). Removed about 657 px of whitespace across six tabs at 320 by 900. Checked 48 menu pairs, 24 keyboard stops and 16 rejected settings saves. First invalid fields and descriptions now visible, desktop keyboard and error spacing changes intentional. U08 still has the separate deletion request gap. Retain the remaining 37 designs and U01-U12 checks including custom and pointer states, gradient and physical touch evidence.

2026-12-29 [Live editor reset and validation](live_editor_reset_recovery.md). U09 invalid-size reset fixed on four widths. 12 paired layouts kept all 56 button rectangles. Verified 16 individual card resets, six server title resets and three Simple background resets. Desktop reset contrast and keyboard focus intentionally changed. Retain U09 playback and other variants, U08 request gap, remaining custom and pointer states, gradient and physical touch evidence across the 37 designs and U01-U12.

2026-12-29 [Ambient music widget](ambient_widget_controls.md). Eight paired guest views. Long credit excess up to 628 px now zero. All 16 credit centers reachable. Desktop backing, wrapping and focus intentionally changed. Checked simulated playback, pause, refusal and disabled states without audio. Real playback, remaining U09 variants, U08 request gap, custom and pointer states, gradient and physical touch evidence remain within the 37-design and U01-U12 matrix.

2026-12-29 [Comment author focus and color](comment_author_focus.md). 164 pairs, 20 missed name centers reduced to zero, 112 keyboard stops. Six fixed comment surfaces now protect Premium ink when article colors change. Desktop name hit areas, crown alignment, focus and custom gradients changed intentionally. Keep remaining U05 pointer, custom and role cases, U08 request gap, physical touch, playback, gradient pixel and wider 37-design and U01-U12 checks open.

2026-12-29 [Custom photo comment labels](photo_custom_comment_labels.md). 240 pairs. All 276 labels previously exposed to photos now backed. Contrast at least 4.689. Desktop color and fit widths intentional. 160 paired focus stops and 56 final desktop hovers. Custom Stara aleja date, remaining role and palette checks, physical input, playback, gradient pixels and U08 remain open across the 37 designs and U01-U12.

2026-12-29 [Custom photo dates and headings](custom_photo_dates_titles.md). 400 paired views, 160 dates and 96 titles backed, minimum 6.584. Intentional desktop inner panel changes. Explicit overrides preserved. Live editor interaction, other custom states, gradient and device evidence, U08 and wider U01–U12 and 37-design checks remain open.

2026-12-29 [Live date preview](live_date_preview.md). U09, 156 pairs, 24 additional states. Restored 60 photo date panels and adaptive Simple date colors even before saving. All 48 keyboard resets matched, 72 manual states unchanged. Desktop preview ink and backing intentionally updated. Independent title previews, remaining reader roles and palettes, gradient and device checks, U08 and the wider 37-design and U01–U12 matrix remain open.

2026-12-29 [Photo post titles](photo_title_preview.md). U09, 220 pairs. Fixed 64 editor and 32 published font or size mismatches and 12 missing reset panels. All 40 keyboard resets matched. Intentional desktop preview width stabilization and custom typography. Remaining Simple preview colors, other palettes, reader states, gradient and device checks, U08 and the full 37-design and U01–U12 scope remain open.

2026-12-30 [Simple title previews](simple_title_preview.md). U09, 168 pairs. Preserved Pattern and Retro gradients on unrelated saves. Initial header mismatches fell from 36 to zero and post mismatches from 16 to zero. Intentional desktop preview and custom paper ink changes. Keep the custom Retro header, other palettes and roles, gradient and device evidence, U08 and the wider 37-design and U01–U12 checks open.

2026-12-30 [Custom Simple headers](simple_custom_headers.md). U09 and reader views, 264 pairs. Long Retro name at 320 wraps to 3 lines instead of 16. Custom header colors intentionally adjusted on desktop, wide dimensions preserved. Check the Simple article and comment headings in previews and Retro profile name, then other palettes and roles, gradient and device evidence, U08 and the wider 37-design and U01–U12 scope.

2026-12-30 [Simple reader and preview](simple_reader_preview.md). U05 and U09, 240 pairs. Removed 24 byline overflows and matched preview article and comment headings, like switches and Retro identity to published surfaces. Desktop colors and focus changed intentionally. Continue custom Retro sidebar ink, other palettes and roles, gradient and device evidence, U08 and the wider 37-design and U01–U12 scope.

2026-12-30 [Retro sidebar paper](retro_sidebar_paper.md). U05 and U09, 144 pairs and 48 spacing rechecks. Default sidebar text on navy reached 15.039 contrast. Fixed archive focus clipping and preview arrow sizing. Desktop ink and focus changes intentional. Continue other custom box backgrounds and roles, physical input and gradient evidence, U08 and the remaining 37 designs and U01–U12 requirements.

2026-12-30 [Pattern and Image panels](simple_pattern_image_panels.md). U05 and U09, 192 pairs. Fixed 168 profile backing discrepancies, restored readable box content, matched calendar and title previews. Intentional desktop card padding, wrapping and color changes. Preserve the pagination guard. Continue reader actions, other custom and optional surfaces, device and gradient evidence, U08 and the full 37-design U01–U12 scope.

2026-12-30 [Simple reader actions](simple_reader_actions.md). U05, 84 pairs. Following text minimum rose from 1.005 to 4.689 and menu icon minimum from 1.257 to 4.689. All 24 keyboard paths returned focus. Desktop color changes intentional, geometry preserved. Continue wide touch controls, other palettes and roles, physical input and gradient evidence, U08 and the full 37-design U01–U12 scope.

2026-12-30 [Profile targets](wide_profile_controls.md). 42 pairs. Next fix Default right box excess of 14 px at 992. Retain U08, physical input and remaining 37 designs and U01–U12 scope.

2026-12-30 [Sidebar columns and titles](sidebar_columns_and_titles.md). U05 and U06, 96 pairs across six layouts. Document overflow fell from 36 cases to zero and title intrusions from 20 to zero. Intentional wrapping on narrow desktop columns and long content. Continue supported rich content in user boxes, other design families, U08, device and gradient checks within the full 37-design U01–U12 scope.

2026-12-31 [Published box formatting](published_box_formatting.md). U06 and U05, 110 pairs on 11 designs. Document overflow fell from 34 pages to zero, local excess from 120 boxes to zero. Polar article h4 contrast rose from 1.026 to 12.980. Desktop wrapping and color changes intentional. Retain rapid Retro keyboard scrolling at 320, gradient and device evidence, other photo article interiors, U08 and the full 37-design U01–U12 scope.

2026-12-31 [Photo article bodies](photo_article_body.md). U05 and U07. In 64 pairs, local overflow fell from 64 to zero and escaped links from 36 to zero. Factory cloud heading contrast rose from 1.019 to 8.190. Main titles and article widths stayed fixed. Intentional desktop wrapping, reading surfaces and focus. Keep other photo families, custom settings, rapid Retro focus, U08, device and gradient checks open within the 37-design U01–U12 scope.

2026-12-31 [Quoted sources](quoted_sources.md). 112 pairs, source contrast 8.230. Continue ordinary links and headings on Mistično, Staza, Ponoćna and Neon, Asfaltni narrow hover, U08 and remaining 37 designs and U01–U12.

2026-12-31 [Dark photo articles](dark_photo_articles.md). U05 and U07, 32 factory pairs plus 16 override pairs. Minimum ordinary link contrast 11.695. All 64 focus and hover samples passed. Asfaltni quote hover confirmed at 320 and 390. Desktop article backing and link colors changed intentionally. Keep remaining roles, U08, physical device and gradient checks open across 37 designs and U01–U12.

2026-12-31 [Photo article links](photo_article_links.md). Across the remaining 14 designs checked list text at 320 and focus and hover at 390. Five designs received contrast repairs with 60 pairs and 80 interaction checks at four widths. The nine unchanged designs have narrower evidence. Reuse earlier measurements for those nine before checking outstanding detail, wider and custom cases. Keep gradients, physical device evidence, U08 and the full 37-design and U01–U12 scope open.

2026-12-31 [Jedro editor colors](jedro_editor_colors.md). Completed the remaining nine factory article list and detail comparisons by reusing nine phone results and adding 63 views. Fixed forced dark ink on authored backgrounds in Jedro, including desktop. All 16 pairs retained geometry, fonts and control measurements. Keep rapid Retro table focus at 320, gradient and device evidence, custom and role variants, U08 and the full 37-design and U01–U12 scope open.

2026-12-31 [Wide table keyboard return and featured title](table_focus_return.md). Rapid return left 12 of 16 links clipped or hidden before and zero after. Four-width featured post 221 pointer hover confirmed. Preserve the remaining gradient pixel, custom, role, device, U08 and full 37-design and U01–U12 checks.

2026-12-31 [Gradient samples](gradient_samples.md). Recorded 54 element comparisons for featured post 221, Default post 272 dates, Simple Image user boxes and archive on the published pages. Isolated low caption readings varied with JPEG crop alignment. No color change. Keep other role and palette checks, physical device evidence, U08 and the full 37-design and U01–U12 scope open.

2026-12-31 [Comments keyboard destination](comment_jump_focus.md). Guest and restricted reader detail activation on seven photo designs at 390, plus Ponoćna guest and Jedro restricted at 320, 768 and 1440. Offscreen keyboard focus fell from 18 of 20 to zero. Intentional focus transfer and ring include desktop. All 400 paired element measurements matched. Preserve other roles, palette and physical device checks, U08 and the full 37-design and U01–U12 scope.

2026-12-31 [Visitor placement and account focus](visitor_widget_choices.md). Shortened clipped choices at 320 and kept the explanation linked. Restored ring clearance at 390 and 768. Verified 52 keyboard stops per build and five desktop hovers. Desktop resting layout held. Continue published visitor widgets, other roles, custom palettes and device checks. U08 and the full 37-design and U01–U12 scope remain open.

2027-01-01 [Published visitor counters](published_visitor_counters.md). Twelve Default placement comparisons plus 40 lower right pairs across nine catalog themes and one legacy template. Fixed wrapping, a 6 px desktop overrun and contrast on specific themes. The sampled widget widths, horizontal positions and fonts held. Continue the owner statistics link and empty map without location requests, other palettes, device evidence, U08 and the full 37-design and U01–U12 scope.

2027-01-01 [Visitor map and owner link](visitor_map_statistics.md). Verified the missing-library fallback in 16 owner pairs and four guest views. All 16 owner links reached 48 px with visible focus. Enter focused the named statistics region on all four widths. External map rendering and device behavior remain separate. Keep U08, remaining roles and custom palettes and the 37-design and U01–U12 scope open.

## 2027-01-01 U05 saved colors on seven photo designs

[Saved article colors and comment cards](photo_saved_reader_palettes.md) covers 224 list and detail views with three saved pairs and factory settings. No changes were needed for the sampled fields, timestamps or reaction controls. Keyboard checks include settled desktop Edit and Delete. Other roles, designs and hardware input remain separate.

## 2027-01-01 U05 published comment names and mentions

[Stage and night designs](stage_night_comment_names.md) covers nine themes, 144 pairs and keyboard focus on names and mentions. Changes to gradients, five mention colors and two card backgrounds include desktop. Seven phone pairs varied vertically without overflow. Other roles and palettes remain separate.

## 2027-01-01 U05 photo comment names and reactions

[Ten photographic designs](scenic_comment_names_and_actions.md) have 160 pairs for names, mentions and controls. Litica and Podvodna also protect comment ink and action hover. Desktop changes are visual. The 15 to 16 px phone header variation remains open.

## 2027-01-01 U05 rapid comment navigation

[Rapid comment navigation](rapid_comment_navigation.md) covers 24 detail pairs and 16 list pairs. Negative heading tops fell from ten to zero. The change to keyboard scrolling includes desktop. Litica and Podvodna guest and restricted action contrast verified. Nebeski at 390 stayed stable across ten whole viewport reloads. Document clips changed the client width and reproduced the earlier variation.

## 2027-01-01 U05 stage and night actions and dates

[Nine designs](night_role_actions_and_dates.md) have 288 guest and restricted views and 36 keyboard jumps. The factory solid dates on Svemirski and Polarna now have a dark backing including desktop. On Svemirski the action row also has a tablet-only backing. Keep photographic estimates separate from flat background ratios.

2027-01-01. U05 [polar and space profiles and signatures](polar_space_profile_byline.md) covers eight clipped Premium signatures repaired on two phone widths, identity and byline contrast, saved article colors on both themes and four-width focus comparisons. Desktop label surfaces and crown alignment changed intentionally. Other families using post_actions.html still need a targeted check for names escaping the left article edge.

2027-01-01. U05 [shared signature wrapping](shared_byline_wrapping.md) fixed 32 phone cases across Default, Studio, Magazin and Planine in six representative layouts. No geometry changes for the 88 unaffected comparisons including tablet and desktop. The 37-design server contract checks that markup and CSS are present. Premium byline gradient contrast remains open.

2027-01-01. U05 [Premium signature contrast](premium_byline_contrast.md) covers 144 paired list and detail pages and 30 focus and hover comparisons. Desktop colors and focus outlines changed intentionally. No geometry changes. The saved dark Planine article above the signature remains open.

2027-01-01. U05 [Planine saved article colors](mountain_saved_articles.md) covers 88 page pairs and 18 keyboard and pointer comparisons. The saved dark article now reaches 15.519 for the pale body ink. Title and article colors changed intentionally on desktop too. Check the faint profile identity over the photograph separately.

2027-01-01. U05 [Profile contrast on three designs](scenic_profile_contrast.md) covers 120 page pairs and 49 keyboard and hover pairs. Intentional desktop changes include color, focus and crown alignment. Check saved dark article and signature colors on Vodopad and Nebeski next.

2027-01-01. U05 [Vodopad and Nebeski articles and signatures](waterfall_sky_saved_articles.md) covers 120 page pairs and 50 keyboard and hover pairs. Saved #bbbbbb now reaches 8.411 on #112233. Desktop color and focus changes intentional. Factory solid post dates remain open.

2027-01-01. U05 [Post dates on three photographic designs](scenic_post_dates.md) covers 312 list and detail pairs and 12 Tab pairs. The new date contrast includes desktop. Only 12 cases at 320 px changed geometry. The existing 1 px rotated Vodopad corner decoration remains documented.

2027-01-01. U05 [Enlarged dates on three designs](scenic_enlarged_dates.md) covers 312 pairs, 48 extra breakpoint views and five final keyboard checks. Local excess above 1 px fell from 60 cases to zero. Desktop geometry stayed unchanged.

2027-01-02. U05 [Guests and restricted readers](scenic_reader_roles.md). Eight scenic themes, 256 list and detail views with no measured overflow or overlaps, 64 keyboard stops and 40 desktop hover checks. These articles placed the controls below the photo. Short posts over images remain separate.

2027-01-02. U05 [Scenic polls and quizzes](scenic_vote_contrast.md). Repaired six themes and preserved two controls. All 396 four-width pairs kept measured geometry and fonts. Minimum final contrast 5.342. Reuse the recorded long answer, guest, keyboard and hover checks. Short article reactions over photographs remain open.

2027-01-02 U05. [Short post results](short_post_surfaces.md) cover six photo designs and two unchanged controls across 480 pairs, plus 48 Zlatni horizont calendar, date and signature pairs. Reuse these results. Check the profile name and statistics against the bright sunset. Other custom settings, roles and journey gaps remain open.

2027-01-02 U05. [Sunset, cloud and forest profiles](sunset_cloud_forest_profiles.md) cover the previously flagged sunset sidebar and two related designs, including 230 paired views and 62 keyboard stops. Check Premium post signatures on these designs and the forest date separately. Retain the other pending gates.

2027-01-02 U05. [Post signatures and enlarged forest dates](photo_signatures_forest_dates.md) cover three signature palettes and all ten forest date styles at 100 and 170. Reuse 422 paired views and 27 keyboard and hover pairs. Other backgrounds, optional content and journey requirements remain open.

2027-01-02 U05. [Sunset and cloud post headers](sunset_cloud_date_wrapping.md) covers 488 list and detail pairs, 84 additional width probes and 20 author focus and hover pairs. Local excess fell from 162 main views to zero. Long titles and constrained desktop columns can now reflow. Check other shared post headers for collapsed titles when sidebars return. Keep other journey and design requirements open.

2027-01-02 U05. [Four scenic post headers](scenic_sidebar_titles.md) covers 280 paired list and detail views and 20 keyboard pairs. Titles exceeding their column fell from 96 to zero. Enlarged dates can move below the title at 992 and 1024. Ordinary short titles at 1440 retained geometry. Reuse these results alongside the sunset and cloud checks. Other theme groups and journey requirements remain open.
