# Simple Pattern and Simple Image calendar layout

2026-12-22 against 28e9bd0. The linked day used a 44 px minimum inside narrower columns, magnified further by the today transform. On 320, 768 and 991 it intersected both adjacent dates by up to 3.932, 9.833 and 6.182 px respectively.

## Layout and interaction

- Through 991.98 px the post comes first with 24 px top spacing. On the 320 detail viewport the heading moved from y 999 to 245. Tablet sidebars share a row below the article. The linked date measures 44 by 44.
- Weekday labels and days share one scroll region. Seven 44 px tracks, six 6 px gaps and two 4 px insets require 352 px. Only 320 and 390 needed horizontal scrolling in the sample. The hint follows the available container width. Weekday centers aligned within 0.011 px.
- Inspected the initial 320 by 900 viewport and scrolled phone viewports. Tab from Next month reached the region, ArrowRight moved it 40 px and Tab reached day 22 with visible focus. On the 390 Image list the first arrow coincided with page movement and did not scroll the region. Shift+Tab from the day and another right arrow moved it 40 px. No posts, likes or comments submitted.
- **Intentional desktop change** at 992 through 1199.98 only. Less calendar padding and smaller column gaps bring the linked day from 18.113 to 25.545 px at 992 and from 19.24 to 26.672 at 1024. The measured desktop columns, post titles and post actions stayed in place. All sampled rectangles matched at 1200 and 1440. The shared region adds a keyboard stop even when all dates fit.

## Evidence

Hidden browser, authenticated synthetic reader, unliked detail and liked list, both designs at 320, 390, 480, 768, 991, 992, 1024, 1200 and 1440 by 900. Loaded Bootstrap and measured settled transforms. Of 36 paired views, 12 had day collisions before and zero after. No final document or sampled local excess outside the intended scroll region. No measured intersections between navigation children, columns, post actions or heading siblings. Child text fills, backgrounds, fonts and opacity matched. Sampled today used white on #a15e18, ordinary day #6c655f on #f8f4ed, weekdays #675e55 on #fffefb. Month arrows retained 26% white over #fffefb.

Local evidence in z/work/simple-calendar-capacity-comparison.json and simple-calendar-final-*.txt. Four targeted tests, 358 Django tests in 151.079 s and 19 Node tests passed. Django check clean and no migration drift. Remaining work includes the Image list pager and profile drawn over the photograph, custom colors, pointer interactions and other design and journey states.
