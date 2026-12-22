# U05 pointer and narrow comment actions

2026-12-22 on 941ed78. A signed-in synthetic reader with a 115-character name had an editable comment on a new post. Django rendered GET previews in a memory copy of the isolated SQLite fixture, logged the client out and rolled back each fixture. The hidden browser used a real tab pointer on the desktop viewport. No CSS override or physical touch device. No reaction, save or delete request was submitted.

## Results

The table gives contrast against the measured CSS backing including alpha. Each pair of numbers for the author is for 320/390 and 768/1440 respectively. The other desktop columns are settled hover values at 1440. Heights were 900 CSS px.

| Factory theme and route | Like or Unlike and Comments | Author | Edit | Delete | Submit |
| --- | ---: | ---: | ---: | ---: | ---: |
| Studio detail | 5.530 | 4.858 / 5.640 | 18.308 | 6.153 | 6.217 |
| Default detail | 5.782 | 4.974 / 5.782 | 18.358 | 6.167 | 6.191 |
| Dark list | 7.192 | 5.909 / 5.058 | 16.605 | 5.674 | 7.038 |
| Simple Pattern list | 5.582 | 4.956 / 5.598 | 18.351 | 6.165 | 6.196 |

- Pointer moved over Like on detail or Unlike on list, Comments, author, Edit, Delete and Submit in sequence. All 24 desktop targets matched :hover. Icon pseudo-element fills matched their controls. Early readings during the transitions were discarded. Edit and Delete settled at 34 px square with a 5 px horizontal gap between the action group and header. Group opacity and pointer-events went from 0/none to 1/auto over the author and both controls, then back to 0/none on Submit.
- At 320, 390 and 768 with the pointer away, the two 48 px square controls stayed visible and enabled above the header with an 8 px gap. Both icons measured 15.523 on white, Submit 5.169 on blue. Like, Comments and Submit were 48 px high. No positive document or sampled local horizontal excess in the 96 readings.
- Click Edit and Cancel on Studio 320, Dark 390, Simple Pattern 768 and Default 1440 focused the textarea then Edit, with aria-expanded true then false and the 139-character text back in view. Default retained the actions after the pointer left because Edit still had focus. The mouse return did not match :focus-visible. Inspected Dark desktop crop and scrolled Studio 320 viewports with the editor open and closed.
- The initial browser connection timed out during an extra paint check. Reconnected to the existing tab and recorded fresh readings. Reset viewport, closed the tab and stopped the server. Local z/work/u05-reader-pointer.json preserves a compact transcription of the browser measurements. No application changes. Custom colors, physical touch behavior, other theme and role combinations and wider matrix requirements remain separate.
