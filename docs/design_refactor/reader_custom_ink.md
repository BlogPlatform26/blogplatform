# Reader controls on factory backgrounds with custom text

Changing only body text to #ecf4ff left comments almost invisible on Simple Pattern, Simple Image, Simple Retro and Studio. The reader palette now also covers a changed body color on the factory surface. It keeps readable custom ink, otherwise uses the theme's factory ink. Opaque local backing and full opacity avoid losing contrast to card tint and timestamp fading. This intentionally affects desktop reader colors, borders and focus outlines too, including on readable custom palettes. Stored preferences and article content stay untouched.

The hidden browser compared 0aee20c and the revised helper at 320, 390, 768 and 1440 CSS px, height 900. Each row represents 16 pairs. Ratios use child and pseudo-element text fill, opacity and composited CSS backgrounds.

| Case | Sample | Before minimum | After minimum |
| --- | --- | ---: | ---: |
| Factory detail | Comment author | 4.8582 | 4.8582 |
| Pale detail | Comment field | 1.0755 | 6.9494 |
| Pale liked list | Timestamp | 1.0380 | 6.9494 |
| Pale restricted detail | Static count | 6.5706 | 6.9494 |
| #767676 detail | Timestamp | 2.9517 | 4.5037 |
| #264563 detail | Comment word | 8.2264 | 9.3778 |

All 96 pairs retained sampled font sizes and rounded element dimensions. No measured document or local horizontal excess or sampled overlaps. Factory measurements matched. Like and thumb contrast on the pale interactive samples remained at least 5.5302. Inspected Simple Image comment crops at 390 before and after.

On all 16 pale detail pairs Tab from Comments reached Edit. Enter opened the field, Tab reached Save then Cancel, and Enter returned focus to Edit. All 160 observations showed keyboard focus. Minimum edit ink contrast improved from 1.1081 to 6.9494. No submissions. The synthetic Django snapshots used a memory backup with rollback and logout. Server restarted after the application change, then stopped. Hidden tab closed and viewport reset.

The test pins the factory surface because an inherited Simple Pattern preference originally supplied #fbe9b1. 12 targeted, 373 Django tests in 109.915 seconds and 20 Node tests passed. Django check and migration dry run clean. Local z/work evidence includes u05-reader-ink-{before,after,comparison}.json (server data and transcribed browser aggregates) and u05-reader-ink-{targeted,check,migrations,node,suite}.txt. Other palettes, pointer states and the remaining matrix are separate.
