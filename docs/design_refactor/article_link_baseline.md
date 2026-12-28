# Published article links before repair

At 579ae83 a signed-in synthetic reader opened the blog and post detail at 320, 390, 768 and 1440 by 900 CSS px. Both a plain link and a link containing strong text were measured inside a paragraph in the same post. Across 88 views, the two runs of text in each design shared the same computed fill, background stack, size and first font family. No horizontal excess in the document, paragraph or its two immediate ancestors and no collisions between the link fragments. The video fallback is a different control and its ink cannot establish the contrast of these links.

| Factory design | Text fill | Background | Ratio |
| --- | --- | --- | ---: |
| Iznad oblaka | #69789e | #fff7fc | 4.175 |
| Polarna svjetlost | #d8fbff | #f1fbff | 1.043 |
| Šumska svjetlost | #5f7a56 | #f5fbef | 4.524 |
| Simple Pattern | #5b8ea2 | #fffefb | 3.568 |
| Polje lavande | #512767 | #f5e6fa | 9.576 |
| Zlatni horizont | #ffcf9f | #1b0d07 | 13.256 |
| Zlatno polje | #7c4f0f | #fff8e4 | 6.639 |
| Svemirski horizont | #bfd6ff | black | 14.278 |
| Čarobna ljubičasta | #f6c7ff | 84% #210c38 over #542b7e | 11.566 |
| Neonski grad | #8de4ff | conservative gradient bound | ≥13.091 |
| Kraljevska pozornica | #ffcf9f | #2b0d14 | 12.541 |

Neonski grad uses a gradient from 58% #110a27 to 46% #0b081d over #17082f. Taking the maximum of each channel including the base gives #170a2f. This bounds the computed contrast without claiming a pixel sample. In the first four designs, Shift+Tab from the second link to the first reached visible focus and a center hit on all 16 detail samples. All except Simple Pattern showed an underline on the ordinary anchor.

## Repair targets

Polarna svjetlost and Iznad oblaka use generic article anchor ink on different solid reading backgrounds. Scope the repair to anchors within the article body and preserve deliberate editor colors. Simple Pattern inherits a global link rule in blog_design_styles.html. Check the shared Simple Image and Retro branch and custom article backgrounds before changing the defaults. Preserve Šumska svjetlost as a passing control. Verify keyboard and hover states, paired dimensions, desktop and the application suite after repair.

No application change in this measurement pass. The Django client logged out and rolled back the in-memory data before serving loopback snapshots. Hidden tab closed and viewport reset. Local z/work/article-links-before.json records routes and sanitized HTML. article-links-ink.json contains transcribed aggregates in design order. The QA server stopped.
