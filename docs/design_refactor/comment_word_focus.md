# U05 long comments and keyboard focus

On 2026-12-21 the comparison with 4ef4b87 exposed a local overflow that a page-width check missed. The shared template wrapped every word and mention in an inline block with `white-space: nowrap`. Default and some phone designs already overrode it. One shared rule now limits a word to the card width and allows a break inside it when necessary. The first short word kept its dimensions in all samples.

## Browser evidence

The hidden browser used widths 320, 390, 768 and 1440 at height 900. A signed-in synthetic reader viewed their own comment. Django rendered GET-only snapshots from an in-memory copy of the isolated QA database with locmem mail. Templates were reloaded by restarting the server. Original templates for the extra mention comparison were read from Git into Django's in-memory loader. Clients logged out, transactions rolled back, the viewport was reset, the tab closed and test servers stopped.

| Content and routes | Designs | Pairs | Local text overflow before | After |
| --- | --- | ---: | --- | --- |
| 102 letters without spaces, unliked detail and liked blog list | Default, Dark, Polarna svjetlost, Studio | 32 | 20 cases, up to 723 px | 0 |
| Linked @ plus 102 letters, liked detail | Same four and Dark Right | 20 | 14 cases, up to 693 px | 0 |

Document excess was zero even before the fix. Each pair compared the like, comments link, edit, delete, card, text block, last token and first word. Measured horizontal position, dimensions, font size, actual text fill including icon pseudo-elements, backing layers, white space and local excess. No final horizontal excess or intersections between like and comments, edit and delete, or those two buttons and the text. Control sizes, horizontal positions, backgrounds, icon fills and font sizes were unchanged.

**Intentional desktop changes.** Long content can increase card height and move following content down. At 1440 the long word added about 16 px in Dark, Polarna and Studio detail cards. Default retained its height. Edit and delete stayed 34 by 34 on desktop and 48 by 48 on the three smaller widths. Shared mention links now have an underline. Dark and Dark Right inherit readable comment ink. The focus styles below apply on desktop too.

## Link and action contrast

In both dark layouts the old purple #6f2cff gave calculated contrast 2.571 on phones and 1.012 at the two wider sizes. Actual child fill now uses white at 92% opacity. The respective ratios are 13.310 and 5.476 after compositing the 8% or 34% white card over #111. The other three designs kept their measured link fills. All 20 links showed 103 characters, an underline and a blog path. Dark Right at 1440 also matched the full displayed username to the URL.

The action button shadow had overridden the white part of the focus indicator. The navy outline alone had 1.419 contrast on the dark phone card. The settled edit control at 390 and delete at 1440 now show the 5 px white spread behind the navy outline, with 10.930 contrast between the two colors. Mention links get the same focus treatment.

Keyboard sequence on Studio 320, Dark 390, Polarna 768 and Dark Right 1440 started with QA autofocus on the unlike button. Tab reached Comments, Edit and Delete. Shift+Tab and Enter opened the editor. Tab reached Save then Cancel. Enter returned to Edit. Tab then reached Delete, author and mention. All stops matched focus-visible. Inspected scrolled 390 viewport and 1440 desktop crops. No delete, save or like was submitted.

## Verification and limits

Eight targeted tests, 352 Django tests in 127.117 seconds, 19 Node tests, system check and migration dry run passed. The test runner warned about the absent collected staticfiles directory. Local evidence under z/work/u05-focus- includes before, baseline and final render JSON, transcribed comparison JSON and targeted, check, migrations, node and suite logs. The template regression test checks markup and rules. Actual layout evidence comes from the browser.

Pointer hover and press, arbitrary custom colors, other role and focus paths, and desktop target assessment remain open. This comparison covers the stated samples only.
