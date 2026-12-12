# U07 post editor controls and panel width

12 December 2026 · Compared with ca66244 on design-refactor.

## What changed

The dashboard and standalone create and edit forms share post_form_controls.html.
At widths up to 991.98 CSS px, their standard inputs, selects and actions
are 48 px high. The comments label gives a larger clickable area alongside
the unchanged checkbox. Keyboard focus on these controls has a solid 2 px
#084298 outline with 2 px offset at every width (9.36 to 1 against white).

The standalone edit options grid now responds to its available width.
Below 696 px of container width the categories panel uses the space left
after the 380 px settings panel and 16 px gap. Below 540 px the panels
stack. The existing viewport stacking rule through 992 px still applies.
Fields can shrink with the track and long category labels can wrap.

## Paired observations

CUA in the in-app browser, CSS viewport height 900 px. Four routes at
320, 390, 768 and 1440 px give 16 pairs of pages. Nine paired controls
per page cover title, video, image, publication date, tags, comments,
publish and draft, plus category on standalone create or add-image elsewhere.
The final sample also includes the associated comments label.

- At the three smaller widths all 96 non-checkbox observations and 12
  comments labels measured 48 px high. The checkbox itself remains about
  14.4 px (16 on standalone create). Dashboard edit video at 320 was 30 px
  high and standalone edit video was 44 px. Smaller screens intentionally
  use more vertical space. Editor initialization also affects page positions.
- Normal sampled font family, size, weight, line height, text color, control
  fill and immediate background matched. Final first painted ancestors were
  white without images. The baseline records the immediate parent only.
- No document horizontal excess in the 16 pairs. Final sampled controls and
  labels had no pairwise overlap above 0.1 px. No measured form panels
  outside CKEditor exceeded client width by more than 1 px.
- Populated single-line URLs still scroll internally. Dashboard edit had
  70 px of text excess at 320. Standalone edit had 94, 24 and 71 px at
  320, 390 and 768 respectively. Other sampled controls had zero excess.

| Standalone edit viewport | Inner / outer excess before grid repair | Final excess | Final inner width |
| --- | --- | --- | --- |
| 768 | 166 / 148 px | 0 / 0 px | 242.708 px |
| 1440 | 133 / 115 px | 0 / 0 px | 562.667 px |

At 768 the video, image, date and tags fields fit at 217.375 px.
At 1440 the categories panel intentionally narrows from 300 to 166.667 px.
The settings column stays at 380 px. All 36 paired desktop control rectangles
matched within 0.1 px. The focus outline is an intentional desktop change.

## Interaction and evidence

On standalone edit at all four widths, Tab from video reached the image input
and Shift+Tab returned to video. Tab from tags reached comments, publish,
then save draft. All 20 stops were in view with the expected focus outline.
Dashboard edit at 390 also covered image, comments and both actions. Two
label clicks toggled comments off and back on.

At 390, Enter on save draft returned to the draft filter with one result.
Reopening post 293 preserved title, body and video URL. Adding an empty
image input produced two 264 by 48 px fields with zero horizontal excess.
No file was uploaded and no post was published.

Local evidence under z/work includes u07-editor-controls-{fixture,before,after,comparison,cleanup}.json.
The after file transcribes browser measurements as differences from the
baseline, with unchanged dimensions and styles referenced to the baseline.
The pre-repair panel measurements were taken after the first control change.
Four inspected standalone edit views are recorded in
z/outputs/u07-editor-controls-native-{320,390,768,1440}.png. These are
scrolled Chrome viewports, 900 CSS px high at 2x raster scale.

Django check clean, no migration changes and 277 tests passed in 89.335 s.
Logs are in z/work/u07-editor-final-{check,migrations,suite}.txt.
Both QA sessions were logged out, emulation reset, the new tab and separate
Chrome window closed and the local server stopped. Port 8017 had no listener.
Guarded cleanup removed temporary author 2688 and draft 293 only, including
the temporary profile and account status. Owner 2673 was unchanged.

## Remaining work

The fixture had no populated category choices. Check populated and long
categories, CKEditor tools, video iframe fit and focus, playback, native
publishing, scheduling, trash and cancel paths, and further autosave cases.
U07 remains partial. The tablet year selector and broader 37-design and
U01-U12 acceptance work remain open.
