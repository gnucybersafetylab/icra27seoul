# RoboRacer · ICRA 2027 Seoul

Bilingual participant information maintained by RoboRacer Korea for the 32nd RoboRacer Autonomous Racing Competition at ICRA 2027.

- Intended domain: **icra27seoul.roboracer.or.kr**
- Local folder: `/home/jin/hompages/org/korea-race27-icra`
- GitHub repository: `gnucybersafetylab/icra27seoul`
- Korean pages at `/`; English pages at `/en/`.

## Preview

```sh
python3 -m http.server 3002 --bind 0.0.0.0
```

Public preview on the current host: http://117.16.152.123:3002/. Bind to 127.0.0.1 instead if only a local preview is needed. PNU27 remains on port 8200.

## Edit and build

```sh
python3 tools/build_site.py
python3 tools/check_site.py
```

No dependency installation is needed. Edit `content/ko.json` and `content/en.json` together. Each locale contains the seven page bodies and localized titles. Source references are centralized in `content/sources.json`; body links use `{{source:key}}` tokens resolved by the generator, shared markup is in `templates/page.html`. The generated HTML and sitemap are committed for direct static hosting. Do not hand-edit generated HTML.

Shared style is in `assets/site.css` and mobile navigation in `assets/site.js`. The source-review date is in `tools/build_site.py`; update it only after actually rechecking the cited sources.

## Source status

Source review date: **2026-12-11**. See the source panel on every page.

- Conference: May 24–28, 2027; COEX Seoul.
- ICRA general competitions notice: May 25–27. International RoboRacer timeline: activities May 25–28 including finals on May 28. This discrepancy remains visible.
- ICRA overview mentions 3D off-road multi-agent racing. The international homepage describes time trials/head-to-head; event-specific format is still TBD. Neither is presented as a finalized format.
- International registration timeline lists Feb 4 opening and Apr 18 closing, but registration page currently displays Closed. No active signup or countdown is invented.
- General rules are marked 3.2026-draft; do not treat estimated limits as finalized event requirements.
- We do not collect applications or personal information. International event links provide the actual registration process.

## Artwork

`assets/hero-seoul.png` is generated promotional art created with the built-in imagegen tool, not a photograph of an actual venue or track. The site footer explains this in both languages. `assets/favicon.png` and the base CSS/mobile pattern are reused from the PNU27 site; no PNU event content or application form is included.

## GitHub Pages and DNS

Publish the repository root from `main` using Settings → Pages → Deploy from a branch → main → /(root). Files are static and `.nojekyll` is included. Set Custom domain to `icra27seoul.roboracer.or.kr`.

DNS record: CNAME host `icra27seoul` → `gnucybersafetylab.github.io.` (TTL 600). After DNS resolves and the certificate is ready, enable Enforce HTTPS. The root CNAME is prepared; it does not create or configure a remote GitHub repository by itself.

Local implementation and preview do not publish a new GitHub Pages site or change DNS. The existing international site at https://icra2027-race.roboracer.ai/ remains the source for its event registration and rules.
