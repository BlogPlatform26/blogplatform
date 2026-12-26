# U04 public author page across saved designs

The public page uses a 95% white card even on blogs with dark backgrounds. On Simple Image the white title almost disappeared over the bookshelf photograph. Dark and Simple Pattern had the same problem with factory headings. On Litica noći the question field used white text on a transparent surface. A saved Simple Image text color gave #e6e6e6 on white.

The author card now keeps each heading color that meets 4.5 to 1 on #f2f2f2, the conservative dark endpoint of the card. Other headings use #3f3128. The author’s saved palette and the blog itself stay unchanged. The back button and guest sign-in link use darker local colors. Question text now has a solid backing, a visible border and a keyboard outline. Dark and Dark Plus retain dark fields.

## Browser verification

The hidden browser compared cf9902e and the revised template at 320, 390, 768 and 1440 CSS px, height 900. Guests and signed-in readers saw ten fixtures covering Default with stock and custom colors, Simple Image with light text, Simple Pattern, Dark, Dark Plus, Classic, Studio with readable custom headings, Litica noći and Vodopad u magli. The fixtures include a long unbroken blog name, three external links and the reader's existing long private question. The server used a memory backup of the isolated QA database, rolled back each fixture and logged out test clients. It restarted after template changes and served GET snapshots only.

| Element | Before | After |
| --- | ---: | ---: |
| Main heading | 1.000 | 7.529 |
| Section headings | 1.000 | 4.719 |
| Guest sign-in | 2.350 | 8.382 |
| Back to blog | 4.198 | 7.320 |
| Three author links | 8.831 | 8.831 |

These are minimum contrast ratios across both black and white behind the measured card layers, using computed child fill, background and opacity. They bound the final dark ink over arbitrary underlying pixels. They are not sampled photograph colors. A 320 px Vodopad Back transition measured 6.663 before settling to 7.320. Studio kept #264563 and #703438. The link measurements include the extra translucent information tile.

- All 80 pairs had no measured document or card horizontal excess or overlap between separate sampled text and controls. The guest login link is nested in its explanatory line. Sampled font properties, fragment sizes and horizontal positions matched.
- All 40 reader pairs included a typed question without submission. Width and 16 px font stayed unchanged. **Intentional desktop and mobile change** on Default, Dark, Dark Plus and Classic in these samples. Removing a post-comment height override restored four rows from 50 to 117.33 px, moving subsequent content down 67.33 px. Other measured fields stayed at 109.33 px. Color, border and focus changes also apply on desktop. Four typed lines fit without vertical scrolling in Dark at 390 and Simple Image at 1440. Inspected both viewport crops and the Simple Image title at 320.
- Simple Image at each width had six keyboard focus observations per role before and after. Tab from Back, Shift+Tab back, then Tab through the long social URL, short URL and website led to login or the question field. All 96 observations matched focus-visible. No external link opened. The viewport was reset, the tab closed and the server stopped.
- Eight focused tests, 368 Django tests in 119.787 seconds and 20 Node tests passed. Django check and migration dry run clean. Existing collected staticfiles directory warning. Local evidence under z/work uses u04-public-backings-server.json, u04-public-backings-comparison.json (transcribed browser aggregates) and u04-public-backings-{targeted,check,migrations,node,suite}.txt.

This closes the sampled public backing, heading, input and content-link keyboard checks. Pointer hover and active states and the remaining design and journey checks stay open.
