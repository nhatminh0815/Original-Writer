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
    "zh-cn": "中文", "ja": "日本語", "vi": "Tiếng Việt",
}


def build(output: Path) -> None:
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output directory must be empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    downloads = output / "downloads"
    downloads.mkdir()
    for language in LANGUAGES:
        package(downloads / f"authentic-ai-{language}.zip", language)
    shutil.copyfile(ROOT / "assets/original-writer-banner.png", output / "banner.png")
    options = "\n".join(
        f'<option value="{code}">{html.escape(NAMES[code])}</option>' for code in LANGUAGES
    )
    links = "\n".join(
        f'<li><a href="downloads/authentic-ai-{code}.zip" download>'
        f'{html.escape(NAMES[code])}</a></li>' for code in LANGUAGES
    )
    page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Install Original Writer</title>
<style>
* { box-sizing: border-box } html { scroll-behavior: smooth }
body { margin: 0; background: #fff8f0; color: #14213d; font: 16px/1.65 system-ui, sans-serif }
a { color: inherit } .wrap { max-width: 1120px; margin: auto; padding: 0 24px }
header { border-bottom: 1px solid #ded2bd } nav { display:flex; align-items:center; justify-content:space-between; gap:20px; padding:20px 0 }
.brand { font: bold 25px Georgia, serif; text-decoration:none } .navlinks { display:flex; gap:24px; font-size:14px }
.hero { display:grid; grid-template-columns: 1.4fr 1fr; gap:72px; align-items:center; padding:80px 0 }
h1,h2,h3 { font-family: Georgia,serif; line-height:1.13 } h1 { font-size:clamp(38px,5vw,62px); margin:18px 0 }
h2 { font-size:36px; margin:12px 0 22px } h3 { font-size:22px }
.eyebrow { color:#7e5705; font-size:12px; font-weight:700; letter-spacing:.12em; text-transform:uppercase }
.hero p { max-width: 620px; color:#4b463b; font-size:18px }
.button { display:inline-block; background:#14213d; color:white; padding:13px 20px; border-radius:6px; text-decoration:none; font-weight:600 }
.secondary { display:inline-block; margin:12px 18px; font-weight:600 }
.folio,.panel,.card { border:1px solid #ded2bd; border-radius:8px; padding:28px; background:#fff }
.folio { background:#f6eddd } .folio p { font-size:14px; margin:16px 0 }
section.band { padding:64px 0; border-top:1px solid #e8dfd1 } .tint { background:#f6eddd }
.panel { max-width:760px } label { display:block; font-size:13px; font-weight:700; margin-bottom:6px }
.controls { display:flex; gap:12px; align-items:stretch } select { flex:1; min-width:0; padding:12px; border:1px solid #cec6b7; border-radius:5px; background:#fffaf4; font:inherit; color:inherit }
.helper { font-size:13px; margin-bottom:0 } .cards { display:grid; grid-template-columns:1fr 1fr; gap:20px }
.card h3 { margin-top:0 } code { background:#f6eddd; padding:2px 5px; overflow-wrap:anywhere }
details { margin-top:22px } ul { columns:2 } footer { border-top:1px solid #ded2bd; padding:28px 0; font-size:14px }
:focus-visible { outline:3px solid #7e5705; outline-offset:3px }
@media(max-width:700px) { .hero,.cards { grid-template-columns:1fr; gap:24px } .hero { padding:48px 0 } .navlinks a:not(:last-child) { display:none } .controls { flex-direction:column } .button { text-align:center } h2 { font-size:30px } }
</style></head><body>
<header><nav class="wrap"><a class="brand" href="#top">✒ Original Writer</a><div class="navlinks"><a href="#installer">Install</a><a href="#modes">Modes</a><a href="#example">Example</a><a href="https://github.com/nhatminh0815/Original-Writer">GitHub ↗</a></div></nav></header>
<main id="top">
<div class="wrap hero"><div><span class="eyebrow">Open-source agent skill · 27 languages</span>
<h1>Audit formulaic prose. Keep your own voice on the page.</h1>
<p>Find repetitive writing patterns and revise with your own voice. Original Writer works inside your AI agent and keeps you in control of every edit.</p>
<a class="button" href="#installer">Choose your language</a><a class="secondary" href="https://github.com/nhatminh0815/Original-Writer">View source repository ↗</a></div>
<aside class="folio"><span class="eyebrow">An editorial tool</span>
<p><strong>One language per download</strong><br>Get the skill and references for your selected language.</p>
<p><strong>Works with your AI agent</strong><br>Use it with Codex, Claude Code, Gemini CLI, GitHub Copilot and Cursor.</p>
<p><strong>Editorial clues, not a verdict</strong><br>Writing patterns cannot establish who wrote a text.</p></aside></div>
<section class="band tint" id="installer"><div class="wrap"><span class="eyebrow">Step 1 · Language installer</span>
<h2>Download your language pack</h2><div class="panel"><label for="language">Language</label><div class="controls">
<select id="language">OPTIONS</select><a class="button" id="download" href="downloads/authentic-ai-en.zip" download>Download skill ZIP</a></div>
<p class="helper">Downloads only the selected language.</p>
<details><summary>All direct download links</summary><ul>LINKS</ul></details></div></div></section>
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
<section class="band tint"><div class="wrap"><span class="eyebrow">Transparency</span><h2>Your words, your judgment.</h2><p>Original Writer provides editorial suggestions in your AI agent. It cannot determine authorship. Phrase-based metrics are primarily English-oriented.</p></div></section>
</main><footer><div class="wrap">Original Writer · Open-source agent skill &nbsp; <a href="https://github.com/nhatminh0815/Original-Writer">GitHub</a></div></footer>
<script>
const language = document.getElementById('language');
const download = document.getElementById('download');
const preferred = navigator.language.toLowerCase();
const codes = Array.from(language.options, option => option.value);
const match = codes.includes(preferred) ? preferred :
  (preferred.startsWith('zh') ? 'zh-cn' : preferred.split('-')[0]);
if (codes.includes(match)) language.value = match;
function updateDownload() {
  download.href = 'downloads/authentic-ai-' + language.value + '.zip';
}
language.addEventListener('change', updateDownload);
updateDownload();
</script></body></html>
"""
    (output / "index.html").write_text(
        page.replace("OPTIONS", options).replace("LINKS", links), encoding="utf-8")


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
