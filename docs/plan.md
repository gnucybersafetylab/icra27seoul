# ICRA 2027 site implementation plan

Goal: standalone bilingual participant information site based on sourced ICRA/RoboRacer content.
Architecture: content/ko.json and content/en.json + templates/page.html + tools/build_site.py generate fourteen HTML pages. Shared assets, root CNAME, .nojekyll and sitemap.

- [x] Create original content in both languages with sources, verification date and conflicting dates/format warnings.
- [x] Build shared template, paired language switch, mobile menu and Seoul hero.
- [x] Generate static pages and copy into ../korea-race27-icra, initialize separate Git repository.
- [x] Run build determinism, local links/fragments, language round trips, draft status and source metadata checks.
- [x] Serve on free allowed port 3002 and verify desktop/mobile navigation, link behavior and no overflow.
- [x] Independent source/code review and final artifact verification.

Preserve existing PNU and main Korea sites. No unsourced event details or copied PNU application. Do not create external repository or publish until requested; leave explicit deployment instructions.
