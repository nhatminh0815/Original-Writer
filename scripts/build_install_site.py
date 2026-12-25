"""Build a static GitHub Pages language picker and its downloadable skill ZIPs."""
import argparse
import html
from pathlib import Path
import shutil

from package_skill import LANGUAGES, ROOT, package

NAMES = {
    "en": "English", "bg": "Български", "hr": "Hrvatski", "cs": "Čeština",
    "da": "Dansk", "nl": "Nederlands", "et": "Eesti", "fi": "Suomi",
    "fr": "Français", "de": "Deutsch", "el": "Ελληνικά", "hu": "Magyar",
    "ga": "Gaeilge", "it": "Italiano", "lv": "Latviešu", "lt": "Lietuvių",
    "mt": "Malti", "pl": "Polski", "pt": "Português", "ro": "Română",
    "sk": "Slovenčina", "sl": "Slovenščina", "es": "Español", "sv": "Svenska",
    "hi": "हिन्दी", "ar": "العربية", "zh-cn": "中文", "ja": "日本語", "vi": "Tiếng Việt",
    "ko": "한국어",
    "zh-tw": "繁體中文",
    "th": "ไทย",
    "id": "Bahasa Indonesia",
    "ms": "Bahasa Melayu",
    "fil": "Filipino",
    "bn": "বাংলা",
    "ur": "اردو",
    "fa": "فارسی",
    "tr": "Türkçe",
    "he": "עברית",
    "ta": "தமிழ்",
    "te": "తెలుగు",
    "ne": "नेपाली",
    "si": "සිංහල",
    "km": "ភាសាខ្មែរ",
    "lo": "ລາວ",
    "my": "မြန်မာ",
    "mn": "Монгол",
    "kk": "Қазақша",
    "uz": "O‘zbekcha",
    "ky": "Кыргызча",
    "tg": "Тоҷикӣ",
    "tk": "Türkmençe",
    "az": "Azərbaycanca",
    "hy": "Հայերեն",
    "ka": "ქართული",
    "ru": "Русский",
    "ps": "پښتو",
    "mr": "मराठी",
    "gu": "ગુજરાતી",
    "kn": "ಕನ್ನಡ",
    "ml": "മലയാളം",
    "pa": "ਪੰਜਾਬੀ",
    "or": "ଓଡ଼ିଆ",
    "as": "অসমীয়া",
    "tet": "Tetun",
    "sd": "سنڌي",
    "ku": "Kurdî (Kurmancî)",
}


# Flags identify a representative country, not every place the language is spoken.
COUNTRIES = {
    "en": "GB", "bg": "BG", "hr": "HR", "cs": "CZ", "da": "DK",
    "nl": "NL", "et": "EE", "fi": "FI", "fr": "FR", "de": "DE",
    "el": "GR", "hu": "HU", "ga": "IE", "it": "IT", "lv": "LV",
    "lt": "LT", "mt": "MT", "pl": "PL", "pt": "PT", "ro": "RO",
    "sk": "SK", "sl": "SI", "es": "ES", "sv": "SE", "zh-cn": "CN",
    "ja": "JP", "vi": "VN", "hi": "IN", "ar": "SA",
    "ko": "KR",
    "zh-tw": "TW",
    "th": "TH",
    "id": "ID",
    "ms": "MY",
    "fil": "PH",
    "bn": "BD",
    "ur": "PK",
    "fa": "IR",
    "tr": "TR",
    "he": "IL",
    "ta": "IN",
    "te": "IN",
    "ne": "NP",
    "si": "LK",
    "km": "KH",
    "lo": "LA",
    "my": "MM",
    "mn": "MN",
    "kk": "KZ",
    "uz": "UZ",
    "ky": "KG",
    "tg": "TJ",
    "tk": "TM",
    "az": "AZ",
    "hy": "AM",
    "ka": "GE",
    "ru": "RU",
    "ps": "AF",
    "mr": "IN",
    "gu": "IN",
    "kn": "IN",
    "ml": "IN",
    "pa": "IN",
    "or": "IN",
    "as": "IN",
    "tet": "TL",
    "sd": "PK",
    "ku": "IQ",
}


def flag(code: str) -> str:
    return "".join(chr(0x1F1E6 + ord(letter) - ord("A")) for letter in COUNTRIES[code])


def language_icon(code: str) -> str:
    path = f"{COUNTRIES[code].lower()}.png"
    return path if (ROOT / "assets/flags" / path).is_file() else "globe.svg"


def build(output: Path) -> None:
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output directory must be empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    downloads = output / "downloads"
    downloads.mkdir()
    for language in LANGUAGES:
        package(downloads / f"authentic-ai-{language}.zip", language)
    shutil.copyfile(ROOT / "assets/original-writer-logo.png", output / "logo.png")
    shutil.copytree(ROOT / "assets/flags", output / "flags")
    options = "\n".join(
        f'<option value="{code}">{html.escape(NAMES[code])}</option>' for code in LANGUAGES
    )
    choices = "\n".join(
        f'<button type="button" class="language-option" data-code="{code}" '
        f'data-name="{html.escape(NAMES[code], quote=True)}" data-flag="{flag(code)}">'
        f'<span class="language-label"><img class="flag" src="flags/{language_icon(code)}" alt="" loading="lazy"> {html.escape(NAMES[code])}</span>'
        f'<span>{code.upper()}</span></button>' for code in LANGUAGES
    )
    links = "\n".join(
        f'<li><a href="downloads/authentic-ai-{code}.zip" download>'
        f'{html.escape(NAMES[code])}</a></li>' for code in LANGUAGES
    )
    page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Audit formulaic writing and revise with your own voice. Download the Original Writer agent skill.">
<title>Install Original Writer</title>
<script>
try {
  const savedTheme = localStorage.getItem('original-writer-theme');
  if (savedTheme === 'dark' || savedTheme === 'light') document.documentElement.dataset.theme = savedTheme;
  else document.documentElement.dataset.theme = matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
} catch (_) {}
</script>
<style>
* { box-sizing:border-box }
html { scroll-behavior:smooth }
body { margin:0; background:#f3f6fc; color:#15243f; font:16px/1.65 system-ui,sans-serif }
a { color:inherit }
.wrap { max-width:1120px; margin:auto; padding:0 24px }
header { position:sticky; top:0; z-index:5; background:rgba(248,250,255,.94); border-bottom:1px solid #cdd8ea; box-shadow:0 6px 26px #1a356b0d; backdrop-filter:blur(14px) }
nav.wrap { min-height:78px; display:flex; align-items:center; justify-content:space-between; gap:20px; padding:20px 24px }
.brand { display:flex; align-items:center; gap:10px; color:#1b315b; font:bold 25px Georgia,serif; text-decoration:none; letter-spacing:-.03em }
.brand img { width:38px; height:38px; object-fit:contain; mix-blend-mode:multiply }
.navlinks { display:flex; gap:5px; align-items:center; margin-left:auto; background:#e5edf9; border:1px solid #cedcf0; border-radius:12px; padding:5px; font-size:14px }
.navlinks a { padding:8px 13px; border-radius:8px; color:#30456a; white-space:nowrap; text-decoration:none; font-weight:600; transition:background .2s,color .2s }
.navlinks a:hover { background:#fff; color:#2855a2 }
.navlinks a:last-child { color:#2855a2; border-left:1px solid #c6d4e9; border-radius:0; margin-left:8px; padding-left:20px }
.navlinks a:last-child:hover { background:transparent; color:#386fbf }
.hero { position:relative; text-align:center; padding:90px 24px 80px; background:radial-gradient(ellipse at 50% 0%,#dceaff,transparent 65%) }
.hero::before { content:''; position:absolute; width:650px; height:420px; top:-80px; right:calc(50% - 325px); background:radial-gradient(circle,#c8dcfb,transparent 70%); opacity:.7; z-index:-1; pointer-events:none }
.hero > div:first-child { max-width:860px; margin:auto }
.eyebrow { color:#365fa5; font-size:12px; font-weight:700; letter-spacing:.13em; text-transform:uppercase }
.hero .eyebrow { display:inline-block; padding:7px 15px; border:1px solid #cddbf1; background:#ffffffbb; border-radius:999px; letter-spacing:.07em; box-shadow:0 5px 20px #2c579010 }
h1,h2,h3 { font-family:system-ui,sans-serif; line-height:1.13; text-wrap:balance }
.hero h1 { color:#142748; font-size:clamp(42px,6.6vw,76px); line-height:1.04; letter-spacing:-.06em; font-weight:750; max-width:860px; margin:24px auto }
.hero h1::after { content:''; display:block; width:70px; height:4px; background:#547fcb; border-radius:4px; margin:24px auto 0 }
.hero > div > p { margin:0 auto 28px; max-width:620px; color:#455a77; font-size:18px; line-height:1.75 }
h2 { font-size:36px; margin:12px 0 22px; letter-spacing:-.035em }
h3 { font-size:22px; letter-spacing:-.035em }
.button { display:inline-block; background:#2856a0; border:1px solid #2856a0; color:white; padding:13px 20px; border-radius:12px; text-decoration:none; font-weight:600; box-shadow:0 6px 0 #9fb9e6; transition:transform .2s,box-shadow .2s,background .2s }
.button:hover { background:#376ec3; transform:translateY(-3px); box-shadow:0 9px 0 #9fb9e6 }
.button:active { transform:translateY(3px); box-shadow:0 3px 0 #9fb9e6 }
.hero .button { border-radius:999px; padding:15px 25px; box-shadow:0 10px 24px #2856a035 }
.hero .button:hover { box-shadow:0 14px 28px #2856a04a }
.secondary { display:inline-block; font-weight:600; border:1px solid #b9c9e2; padding:14px 22px; border-radius:999px; text-decoration:none; margin:8px }
.secondary:hover { background:#fff }
.folio { display:grid; grid-template-columns:repeat(3,1fr); gap:16px; margin:65px auto 0; max-width:1000px; text-align:left }
.folio > .eyebrow { display:none }
.folio p { font-size:14px; padding:24px; margin:0; background:#fff; border:1px solid #e0e9f5; border-radius:14px; box-shadow:0 12px 32px #19396b0d }
.feature-icon { display:block; width:24px; height:24px; margin-bottom:16px; color:#4777ba }
.folio strong { color:#28579b }
section.band { padding:92px 0; border-top:1px solid #dbe5f3; scroll-margin-top:92px }
section.band .wrap > p { max-width:68ch }
section.band.compact { padding:60px 0 }
.tint { background:#e8eef9 }
.panel { max-width:760px; padding:36px; background:#fff; border:1px solid #d6e2f2; border-radius:20px; box-shadow:0 25px 65px #1c3e7316 }
label { display:block; font-size:13px; font-weight:700; margin-bottom:6px }
.controls { display:flex; gap:12px; align-items:stretch }
select { flex:1; min-width:0; min-height:50px; padding:12px; border:1px solid #aabedc; border-radius:5px; background:#f6f9ff; font:inherit; color:inherit }
.helper { font-size:13px; margin-bottom:0 }
.cards { display:grid; grid-template-columns:1fr 1fr; gap:20px }
.card { padding:28px; background:#fbfcff; border:1px solid #d7e2f2; border-radius:18px; box-shadow:0 18px 45px #1c3e730c; transition:transform .2s,box-shadow .2s }
.card:hover { transform:translateY(-4px); box-shadow:0 18px 36px #4e3b221c }
.card h3 { margin-top:0; color:#20497f }
code { background:#e8eef9; padding:2px 5px; overflow-wrap:anywhere }
details { margin-top:22px }
ul { columns:2 }
footer { border-top:1px solid #ded2bd; padding:28px 0; font-size:14px }
:focus-visible { outline:3px solid #376ec3; outline-offset:3px }
.picker-wrap { position:relative; flex:1; min-width:0 }
.picker { margin:0; position:relative }
.picker summary { list-style:none; cursor:pointer; display:flex; align-items:center; justify-content:space-between; min-height:54px; padding:12px 17px; background:#fff; border:1px solid #b8cce8; border-radius:12px; font-weight:650; box-shadow:0 4px 14px #24477c0b }
.picker-chevron { flex:none; display:block }
.picker summary::-webkit-details-marker { display:none }
.picker[open] summary { border-color:#376ec3; box-shadow:0 0 0 3px #8fb4ec55 }
.picker-menu { position:absolute; z-index:4; top:calc(100% + 8px); left:0; right:0; padding:14px; background:#fff; border:1px solid #d5e0f0; border-radius:16px; box-shadow:0 22px 50px #19396b30 }
.picker-menu label { font-size:12px; color:#425d84 }
.picker-menu input { width:100%; padding:11px 12px; border:1px solid #b8cce8; border-radius:9px; font:inherit }
.language-options { max-height:240px; overflow:auto; margin-top:8px }
.language-option { width:100%; border:0; background:transparent; color:#172b4c; text-align:left; padding:10px 12px; border-radius:8px; cursor:pointer; font:inherit; display:flex; justify-content:space-between }
.language-option[hidden] { display:none }
.language-option:hover,.language-option:focus-visible { background:#e9f1ff }
.language-option > span:last-child { color:#5b7295; font-size:12px }
.language-label { display:flex; align-items:center; gap:10px }
.flag { width:24px; height:18px; object-fit:cover; border-radius:2px; display:inline-block }
.no-results { font-size:14px; color:#536783 }
@media(max-width:700px) {
 header { position:relative }
 nav.wrap { min-height:0; flex-wrap:wrap; gap:8px; padding:12px 20px }
 .brand { font-size:22px } .brand img { width:32px; height:32px }
 .navlinks { width:100%; overflow-x:auto; gap:2px; padding:4px; scrollbar-width:thin }
 .navlinks a { flex:1 0 auto; text-align:center; padding:7px 10px }
 .hero { padding:60px 24px } .hero h1 { font-size:clamp(38px,10vw,55px) }
 .hero::before { width:100%; right:0 }
 .folio { grid-template-columns:1fr; margin:45px 0 0 }
 .folio p { padding:20px 22px }
 section.band { padding:60px 0; scroll-margin-top:20px }
 section.band.compact { padding:44px 0 }
 .panel { padding:22px } .controls { flex-direction:column } .picker-wrap { width:100% }
 .cards { grid-template-columns:1fr } .button { text-align:center } h2 { font-size:30px }
}

/* Motion communicates opening and interaction without hiding content. */
@media (prefers-reduced-motion:no-preference) {
 .hero > div:first-child { animation:arrive .55s cubic-bezier(.2,.7,.2,1) both }
 .folio { animation:arrive .6s cubic-bezier(.2,.7,.2,1) .08s both }
 .picker[open] .picker-menu { animation:open-menu .18s ease-out both; transform-origin:top center }
 .picker-chevron { transition:transform .2s ease }
 .picker[open] .picker-chevron { transform:rotate(180deg) }
 @keyframes arrive { from { opacity:0; transform:translateY(12px) } to { opacity:1; transform:translateY(0) } }
 @keyframes open-menu { from { opacity:0; transform:translateY(-5px) } to { opacity:1; transform:translateY(0) } }
}
@media(prefers-reduced-motion:reduce) { html { scroll-behavior:auto } *,*::before,*::after { transition:none !important; animation:none !important } .card:hover,.button:hover { transform:none } }

.theme-toggle { appearance:none; cursor:pointer; display:grid; place-items:center; width:42px; height:42px; border:1px solid #c6d4e9; border-radius:50%; background:transparent; color:#203b6a; font:24px/1 system-ui,sans-serif; flex:none }
.theme-switcher { position:relative; margin:0; flex:none }
.theme-switcher[hidden] { display:none }
.theme-switcher summary { list-style:none }
.theme-switcher summary::-webkit-details-marker { display:none }
.theme-menu { position:absolute; z-index:8; right:0; top:calc(100% + 10px); width:170px; padding:6px; border:1px solid #cedcf0; border-radius:14px; background:#fff; box-shadow:0 12px 30px #15243f26 }
.theme-menu label { display:flex; align-items:center; gap:10px; cursor:pointer; padding:10px; margin:0; border-radius:8px; font-size:14px }
.theme-menu label:hover,.theme-menu label:has(input:checked) { background:#e5edf9 }
.theme-menu input { margin:0; accent-color:#2856a0 }
html[data-theme="dark"] .theme-menu { background:#192c49; border-color:#3a5070 }
html[data-theme="dark"] .theme-menu label:hover,html[data-theme="dark"] .theme-menu label:has(input:checked) { background:#294b78 }
.theme-toggle:hover { background:#e9f1ff }
html[data-theme="dark"] { color-scheme:dark }
html[data-theme="dark"] body { background:#101a2d; color:#edf3ff }
html[data-theme="dark"] header { background:rgba(15,25,43,.96); border-color:#314261 }
html[data-theme="dark"] .brand { color:#edf3ff }
html[data-theme="dark"] .brand img { mix-blend-mode:normal; border-radius:4px }
html[data-theme="dark"] .navlinks { background:#1b2b45; border-color:#344b6c }
html[data-theme="dark"] .navlinks a { color:#d5e4fa }
html[data-theme="dark"] .navlinks a:hover { background:#30496b; color:#fff }
html[data-theme="dark"] .navlinks a:last-child { background:transparent; color:#9fc4ff; border-color:#405779 }
html[data-theme="dark"] .theme-toggle { background:transparent; border-color:#506888; color:#fff }
html[data-theme="dark"] .hero { background:radial-gradient(ellipse at 50% 0%,#243c62,transparent 65%) }
html[data-theme="dark"] .hero::before { opacity:.15 }
html[data-theme="dark"] .hero h1, html[data-theme="dark"] h2, html[data-theme="dark"] h3 { color:#f1f6ff }
html[data-theme="dark"] .hero > div > p, html[data-theme="dark"] .no-results { color:#c0cfe4 }
html[data-theme="dark"] .eyebrow, html[data-theme="dark"] .folio strong, html[data-theme="dark"] .feature-icon { color:#9fc4ff }
html[data-theme="dark"] .hero .eyebrow { background:#1c304e; border-color:#415c82 }
html[data-theme="dark"] .secondary { border-color:#5a7091 }
html[data-theme="dark"] .secondary:hover { background:#273d5c }
html[data-theme="dark"] .folio p, html[data-theme="dark"] .panel, html[data-theme="dark"] .card { background:#1b2b45; border-color:#3a5070; color:#edf3ff }
html[data-theme="dark"] .tint { background:#15243a }
html[data-theme="dark"] section.band, html[data-theme="dark"] footer { border-color:#33465f }
html[data-theme="dark"] code { background:#30435e; color:#fff }
html[data-theme="dark"] .picker summary, html[data-theme="dark"] .picker-menu, html[data-theme="dark"] .picker-menu input { background:#243754; border-color:#577297; color:#fff }
html[data-theme="dark"] .picker-menu label { color:#d0def2 }
html[data-theme="dark"] .language-option { color:#edf3ff }
html[data-theme="dark"] .language-option:hover, html[data-theme="dark"] .language-option:focus-visible { background:#355477 }
html[data-theme="dark"] .language-option > span:last-child { color:#c1d4ed }
html[data-theme="dark"] :focus-visible { outline-color:#a9ccff }
@media(max-width:700px) { .theme-switcher { margin-left:auto } .navlinks { order:3; margin-left:0 } }
</style><noscript><style>.controls,.helper { display:none }</style></noscript></head><body>
<header><nav class="wrap"><a class="brand" href="#top"><img src="logo.png" alt="">Original Writer</a><div class="navlinks"><a href="#installer">Install</a><a href="#modes">Modes</a><a href="#example">Example</a><a href="https://github.com/nhatminh0815/Original-Writer">GitHub ↗</a></div><details class="theme-switcher" id="theme-switcher" hidden><summary class="theme-toggle" aria-label="Choose theme" title="Choose theme">☼</summary><div class="theme-menu" role="group" aria-label="Theme"><label><input type="radio" name="theme" value="light">Light</label><label><input type="radio" name="theme" value="dark">Dark</label><label><input type="radio" name="theme" value="system">System</label></div></details></nav></header>
<main id="top">
<div class="wrap hero"><div><span class="eyebrow">Open-source agent skill · LANGUAGE_COUNT language editions</span>
<h1>Audit formulaic prose. Keep your own voice on the page.</h1>
<p>Find repetitive writing patterns and revise with your own voice. Original Writer works inside your AI agent and keeps you in control of every edit.</p>
<a class="button" href="#installer">Choose your language</a><a class="secondary" href="https://github.com/nhatminh0815/Original-Writer">View source repository ↗</a></div>
<aside class="folio"><span class="eyebrow">An editorial tool</span>
<p><svg class="feature-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 4h10l4 4v12H5zM15 4v4h4M8 12h8M8 16h6"/></svg><strong>One language per download</strong><br>Get the skill and references for your selected language.</p>
<p><svg class="feature-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="4" y="6" width="16" height="13" rx="3"/><path d="M12 3v3M8 12h.01M16 12h.01M8 16h8"/></svg><strong>Works with your AI agent</strong><br>Use it with Codex, Claude Code, Gemini CLI, GitHub Copilot and Cursor.</p>
<p><svg class="feature-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m4 20 4-.8L19 8l-3-3L5 16zM14 7l3 3M5 16l3 3"/></svg><strong>Editorial clues, not a verdict</strong><br>Writing patterns cannot establish who wrote a text.</p></aside></div>
<section class="band tint" id="installer"><div class="wrap"><span class="eyebrow">Step 1 · Language installer</span>
<h2>Download your language pack</h2><div class="panel"><label for="language">Language</label><div class="controls">
<div class="picker-wrap">
<select id="language" aria-label="Language">OPTIONS</select>
<details class="picker" hidden><summary><span class="language-label"><img class="flag" id="selected-flag" src="flags/gb.png" alt=""><span id="selected-language">English</span></span><svg class="picker-chevron" aria-hidden="true" viewBox="0 0 16 16" width="16" height="16"><path d="m4 6 4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></summary>
<div class="picker-menu"><label for="language-search">Find a language</label><input id="language-search" type="search" placeholder="Search languages" autocomplete="off"><div class="language-options">CHOICES</div><p class="no-results" hidden>No languages found.</p></div></details>
</div><a class="button" id="download" href="downloads/authentic-ai-en.zip" download>Download skill ZIP</a></div>
<p class="helper">Downloads one language edition. New Asian editions have localized quickstarts and skill instructions, with shared references in English. Translations are machine-assisted and need native-speaker review.</p>
<noscript><p>Choose your language from the direct download links below.</p></noscript>
<details id="direct-links"><summary>All direct download links</summary><ul>LINKS</ul></details>
<noscript><style>#direct-links ul { display:block }</style><ul>LINKS</ul></noscript></div></div></section>
<section class="band"><div class="wrap"><span class="eyebrow">Step 2 · Agent installation</span><h2>Install in your AI agent</h2>
<p>Extract the ZIP into your agent's skill directory. The resulting path ends in <code>authentic-ai/SKILL.md</code>.</p>
<p>For Codex, use <code>~/.agents/skills/</code>. For Claude Code, use <code>~/.claude/skills/</code>.</p>
<a href="https://github.com/nhatminh0815/Original-Writer#install">See installation instructions for all supported agents →</a></div></section>
<section class="band tint" id="modes"><div class="wrap"><span class="eyebrow">Two operating modes</span><h2>Audit first. Rewrite in your voice.</h2><div class="cards">
<article class="card"><h3>Audit mode</h3><p>Review passages for formulaic patterns and identify the writing choices worth protecting. Your draft stays untouched.</p></article>
<article class="card"><h3>Voice-anchored rewrite</h3><p>Use your own writing samples to guide revisions while preserving your meaning and uncertainty.</p></article></div></div></section>
<section class="band" id="example"><div class="wrap"><span class="eyebrow">An illustrative example</span><h2>Clearer, while keeping the detail.</h2><div class="cards">
<article class="card"><h3>Before</h3><p>“In conclusion, the backup process plays a vital role in ensuring reliability. I haven't tested the restore on Linux yet.”</p></article>
<article class="card"><h3>After</h3><p>“The backup enables recovery. I haven't tested the restore on Linux yet.”</p></article></div>
<p>Actual rewrites depend on the draft and the author's examples.</p></div></section>
<section class="band tint compact"><div class="wrap"><span class="eyebrow">Transparency</span><h2>Your words, your judgment.</h2><p>Original Writer provides editorial suggestions in your AI agent. It cannot determine authorship. Phrase-based metrics are primarily English-oriented.</p></div></section>
</main><footer><div class="wrap">Original Writer · Open-source agent skill &nbsp; <a href="https://github.com/nhatminh0815/Original-Writer">GitHub</a></div></footer>
<script>
const themeSwitcher = document.getElementById('theme-switcher');
const themeMedia = matchMedia('(prefers-color-scheme: dark)');
let themePreference = 'system';
try {
  const saved = localStorage.getItem('original-writer-theme');
  if (['light', 'dark', 'system'].includes(saved)) themePreference = saved;
} catch (_) {}
function applyTheme() {
  const dark = themePreference === 'dark' || (themePreference === 'system' && themeMedia.matches);
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeSwitcher.querySelector('summary').textContent = dark ? '☾' : '☼';
  themeSwitcher.querySelector('input[value="' + themePreference + '"]').checked = true;
}
themeSwitcher.addEventListener('change', event => {
  if (event.target.name !== 'theme') return;
  themePreference = event.target.value;
  try { localStorage.setItem('original-writer-theme', themePreference); } catch (_) {}
  applyTheme();
  themeSwitcher.open = false;
  themeSwitcher.querySelector('summary').focus();
});
themeMedia.addEventListener('change', () => { if (themePreference === 'system') applyTheme(); });
themeSwitcher.addEventListener('keydown', event => {
  if (event.key === 'Escape' && themeSwitcher.open) {
    themeSwitcher.open = false;
    themeSwitcher.querySelector('summary').focus();
  }
});
document.addEventListener('click', event => {
  if (!themeSwitcher.contains(event.target)) themeSwitcher.open = false;
});
applyTheme();
themeSwitcher.hidden = false;
const language = document.getElementById('language');
const download = document.getElementById('download');
const picker = document.querySelector('.picker');
const selectedLanguage = document.getElementById('selected-language');
const search = document.getElementById('language-search');
const languageOptions = Array.from(document.querySelectorAll('.language-option'));
language.hidden = true;
picker.hidden = false;
picker.querySelector('summary').setAttribute('aria-label', 'Language: ' + language.selectedOptions[0].textContent);
function syncPicker() {
  const selected = languageOptions.find(option => option.dataset.code === language.value);
  selectedLanguage.textContent = language.selectedOptions[0].textContent;
  picker.querySelector('summary').setAttribute('aria-label', 'Language: ' + selectedLanguage.textContent);
  document.getElementById('selected-flag').src = selected.querySelector('img').getAttribute('src');
  languageOptions.forEach(option => {
    option.setAttribute('aria-pressed', String(option.dataset.code === language.value));
  });
}
languageOptions.forEach(option => option.addEventListener('click', () => {
  language.value = option.dataset.code;
  updateDownload();
  syncPicker();
  picker.open = false;
  search.value = '';
  languageOptions.forEach(item => { item.hidden = false; });
  document.querySelector('.no-results').hidden = true;
  picker.querySelector('summary').focus();
}));
search.addEventListener('input', () => {
  const query = search.value.trim().toLocaleLowerCase();
  languageOptions.forEach(option => {
    option.hidden = !option.textContent.toLocaleLowerCase().includes(query);
  });
  document.querySelector('.no-results').hidden = languageOptions.some(option => !option.hidden);
});
picker.addEventListener('toggle', () => {
  if (!picker.open) {
    search.value = '';
    languageOptions.forEach(item => { item.hidden = false; });
    document.querySelector('.no-results').hidden = true;
  }
});
picker.addEventListener('keydown', event => {
  if (event.key === 'Escape' && picker.open) {
    picker.open = false;
    picker.querySelector('summary').focus();
  }
});
document.addEventListener('click', event => {
  if (!picker.contains(event.target)) picker.open = false;
});
const preferred = navigator.language.toLowerCase();
const codes = Array.from(language.options, option => option.value);
const match = codes.includes(preferred) ? preferred :
  (preferred.startsWith('zh') ? (/(hant|tw|hk|mo)/.test(preferred) ? 'zh-tw' : 'zh-cn') : preferred.split('-')[0]);
if (codes.includes(match)) language.value = match;
function updateDownload() {
  download.href = 'downloads/authentic-ai-' + language.value + '.zip';
}
language.addEventListener('change', updateDownload);
updateDownload();
syncPicker();
</script></body></html>
"""
    (output / "index.html").write_text(
        page.replace("OPTIONS", options).replace("LINKS", links).replace("CHOICES", choices).replace("LANGUAGE_COUNT", str(len(LANGUAGES))), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        build(args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Site build failed: {error}\n")


if __name__ == "__main__":
    main()
