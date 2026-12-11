# Verification — 2026-12-11

- `python3 tools/check_site.py`: PASS, 14 pages, 202 local links/assets/fragments, locale round trips, canonical/hreflang, social image, deterministic build and sitemap.
- `node --check assets/site.js`: PASS.
- Live HTTP: all 14 generated pages returned 200 on port 3002.
- Browser: Korean and English homepages at 320, 375, 768 and 1280px have no horizontal overflow; language switch stays visible and desktop toggle is hidden.
- All 14 pages checked at mobile width without horizontal overflow. Source links present on every page. Browser console: no errors.
- Mobile menu opens and its Timeline link stays English; English timeline → Korean timeline → English timeline verified.
- Registration links lead to international event registration and ICRA conference registration. No local form or invented open-registration state.
- Independent read-only review found no important issues; source URL duplication maintenance note was resolved using source tokens in locale content and a centralized registry.
- Seoul hero copied into project, loads over HTTP, and generated-art context appears in both footers.
- Existing Korea and PNU27 source files and preview servers were preserved.
- Independent Git repository initialized, but no new commit/push, remote Pages deployment or DNS change was made.

Preview: http://117.16.152.123:3002/ (Korean), http://117.16.152.123:3002/en/ (English).
