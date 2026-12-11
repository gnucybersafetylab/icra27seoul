#!/usr/bin/env python3
"""Generate a standalone, bilingual static site using only Python stdlib."""
from pathlib import Path
from string import Template
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://icra27seoul.roboracer.or.kr/"
KEYS = ("index", "about", "timeline", "registration", "resources", "visit", "contact")
# Menu follows the participant journey; Registration is the standalone call to action.
MENU = ("about", "timeline", "resources", "visit", "contact")
LABELS = {
    "ko": dict(skip="본문으로 건너뛰기", nav_label="주 메뉴", home_label="홈", language_label="언어 선택", menu="메뉴",
        source_heading="정보 출처와 확인일", source_date="마지막 원문 확인: 2026년 12월 11일 · 일정과 등록 상태는 이후 변경될 수 있습니다.",
        footer_about="RoboRacer Korea가 제공하는 ICRA 2027 서울 대회 참가 안내입니다.",
        artwork_note="대표 이미지는 생성형 홍보 이미지이며 실제 경기장이나 트랙 사진이 아닙니다.", international_label="국제 대회 홈페이지",
        breadcrumb="경로", prev="이전", next="다음", f_event="대회", f_join="참가", f_more="더 보기"),
    "en": dict(skip="Skip to content", nav_label="Main navigation", home_label="Home", language_label="Select language", menu="Menu",
        source_heading="Sources and information date", source_date="Sources last checked: December 11, 2026. Dates and registration status may change after this review.",
        footer_about="ICRA 2027 Seoul participant information maintained by RoboRacer Korea.",
        artwork_note="The hero is generated promotional art, not a photograph of the actual venue or track.", international_label="International event website",
        breadcrumb="Breadcrumb", prev="Previous", next="Next", f_event="Event", f_join="Join", f_more="More"),
}

def filename(key):
    return "index.html" if key == "index" else key + ".html"

def build():
    sources = json.loads((ROOT / "content/sources.json").read_text())
    template = Template((ROOT / "templates/page.html").read_text())
    urls = []
    for lang in ("ko", "en"):
        data = json.loads((ROOT / f"content/{lang}.json").read_text())
        assert tuple(data["pages"]) == KEYS, "Locale page order must match KEYS"
        prefix = "../" if lang == "en" else ""
        output = ROOT / "en" if lang == "en" else ROOT
        output.mkdir(exist_ok=True)
        for key, page in data["pages"].items():
            rel = "" if key == "index" else filename(key)
            ko_url = DOMAIN + rel
            en_url = DOMAIN + "en/" + rel
            other = "../" + filename(key) if lang == "en" else "en/" + filename(key)
            if key == "index":
                other = "../" if lang == "en" else "en/"
            other_lang = "ko" if lang == "en" else "en"
            active = f'<span lang="{lang}" aria-current="true">' + ("한국어" if lang == "ko" else "English") + "</span>"
            alternate = f'<a href="{other}" lang="{other_lang}" hreflang="{other_lang}">' + ("한국어" if lang == "en" else "English") + "</a>"
            language_switch = alternate + active if lang == "en" else active + alternate
            nav = []
            for navkey in MENU:
                current = ' aria-current="page"' if navkey == key else ""
                nav.append(f'<a href="{filename(navkey)}"{current}>{escape(data["pages"][navkey]["title"])}</a>')
            reg_cur = ' aria-current="page"' if key == "registration" else ""
            reg_title = escape(data["pages"]["registration"]["title"])
            nav.append(f'<a class="menu-cta" href="registration.html"{reg_cur}>{reg_title} →</a>')
            nav_cta = f'<a class="nav-cta" href="registration.html"{reg_cur}>{reg_title} <span aria-hidden="true">→</span></a>'
            home_current = ' aria-current="page"' if key == "index" else ""
            idx = KEYS.index(key)
            pager_parts = []
            if idx > 0:
                p = KEYS[idx - 1]
                pager_parts.append(f'<a class="prev" href="{filename(p)}" rel="prev"><small>← {LABELS[lang]["prev"]}</small><strong>{escape(data["pages"][p]["title"])}</strong></a>')
            if idx < len(KEYS) - 1:
                n = KEYS[idx + 1]
                pager_parts.append(f'<a class="next" href="{filename(n)}" rel="next"><small>{LABELS[lang]["next"]} →</small><strong>{escape(data["pages"][n]["title"])}</strong></a>')
            pager = f'<section aria-label="Pagination"><div class="pager">{"".join(pager_parts)}</div></section>' if key != "index" else ""
            footer_event = "".join(f'<a href="{filename(k)}">{escape(data["pages"][k]["title"])}</a>' for k in ("about", "timeline", "resources", "visit"))
            footer_join = "".join(f'<a href="{filename(k)}">{escape(data["pages"][k]["title"])}</a>' for k in ("registration", "contact"))
            if key == "index":
                eyebrow = "제32회 RoboRacer 자율주행 레이싱 대회" if lang == "ko" else "32ND ROBORACER AUTONOMOUS RACING COMPETITION"
                city = "ICRA 2027 서울" if lang == "ko" else "ICRA 2027 SEOUL"
                date_label = "ICRA 학회 기간" if lang == "ko" else "ICRA CONFERENCE DATES"
                venue = "대한민국 서울 · COEX" if lang == "ko" else "COEX · Seoul, Republic of Korea"
                timeline = "대회 일정 확인" if lang == "ko" else "Explore the timeline"
                registration = "참가 안내" if lang == "ko" else "Registration guide"
                bottom = "RoboRacer Korea 참가 안내" if lang == "ko" else "PARTICIPANT INFORMATION BY ROBORACER KOREA"
                schedule_note = "세부 경기 일정은 확인 필요" if lang == "ko" else "DETAILED RACE DATES REQUIRE CONFIRMATION"
                hero = f'''<header class="hero home-hero"><div class="hero-inner"><p class="eyebrow">{eyebrow}</p><h1>RoboRacer<br><span>{city}</span></h1><p class="hero-date-label">{date_label}</p><p class="hero-date">2027. 05. 24. — 05. 28.</p><p class="hero-venue">{venue}</p><p class="hero-note">{schedule_note}</p><div class="actions"><a class="button primary" href="timeline.html">{timeline} →</a><a class="button secondary" href="registration.html">{registration} →</a></div></div></header>'''
            else:
                home_label = LABELS[lang]["home_label"]
                hero = f'''<header class="hero page-hero"><div class="hero-inner"><nav class="breadcrumb" aria-label="{LABELS[lang]["breadcrumb"]}"><a href="index.html">{home_label}</a><span aria-hidden="true">/</span><span>{escape(page["title"])}</span></nav><h1>{escape(page["title"])}</h1><p class="hero-subtitle">{escape(page["subtitle"])}</p></div></header>'''
            source_links = "".join(f'<li><a href="{escape(sources[s]["url"], quote=True)}">{escape(sources[s][lang])} ↗</a></li>' for s in page["sources"])
            title = ("RoboRacer · ICRA 2027 서울" if lang == "ko" else "RoboRacer · ICRA 2027 Seoul")
            if key != "index":
                title = page["title"] + " | " + title
            body = re.sub(r"\{\{source:([a-z]+)\}\}", lambda match: escape(sources[match.group(1)]["url"], quote=True), page["body"])
            if key == "index":
                body += '<section class="community-identity"><a class="identity-emblem" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><img src="assets/roboracer-emblem.png" alt="RoboRacer Korea" width="1024" height="1024" loading="lazy"></a><div><p class="eyebrow">BUILD. RACE. RESEARCH.</p><h2>RoboRacer와 함께하는 자율주행 레이스</h2><p>국내 대회, 제작·학습 자료와 연구 소식을 함께 만나보세요.</p><a class="text-link" href="https://www.roboracer.or.kr/">RoboRacer Korea 살펴보기 ↗</a></div></section>' if lang == "ko" else '<section class="community-identity"><a class="identity-emblem" href="https://www.roboracer.or.kr/" aria-label="RoboRacer Korea"><img src="../assets/roboracer-emblem.png" alt="RoboRacer Korea" width="1024" height="1024" loading="lazy"></a><div><p class="eyebrow">BUILD. RACE. RESEARCH.</p><h2>Part of the RoboRacer community</h2><p>Discover races, learning resources and research across Korea.</p><a class="text-link" href="https://www.roboracer.or.kr/">Explore RoboRacer Korea ↗</a></div></section>'
            html = template.substitute(**LABELS[lang], lang=lang, title=escape(title), description=escape(data["description"], quote=True),
                prefix=prefix, canonical=en_url if lang == "en" else ko_url, ko_url=ko_url, en_url=en_url,
                nav_links="".join(nav), nav_cta=nav_cta, home_current=home_current, pager=pager, footer_event=footer_event, footer_join=footer_join,
                language_switch=language_switch, hero=hero, body=body, source_links=source_links)
            (output / filename(key)).write_text(html)
            urls.append(en_url if lang == "en" else ko_url)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{url}</loc></url>\n" for url in urls) + "</urlset>\n")
    print("Generated 14 pages and sitemap.xml")

if __name__ == "__main__":
    build()
