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
* { box-sizing: border-box } body { margin: 0; background: #f5f0e8; color: #192b44;
font: 1rem/1.6 system-ui, sans-serif } main { max-width: 760px; margin: 3rem auto;
padding: 0 1.25rem 3rem } img { width: 100%; border-radius: 12px } h1 { line-height: 1.2 }
.panel { background: white; padding: 1.5rem; border: 1px solid #d5cabc; border-radius: 12px }
label, select, .download { display: block } select, .download { width: 100%; padding: .8rem;
margin: .5rem 0 1rem; border-radius: 6px; font: inherit } .download { background: #192b44;
color: white; text-align: center; text-decoration: none } a { color: #194f89 }
ul { columns: 2 } :focus-visible { outline: 3px solid #3077cb; outline-offset: 3px }
</style></head><body><main>
<img src="banner.png" alt="Original Writer">
<h1>Install Original Writer</h1>
<p>Choose your language to download the matching skill, references and README.</p>
<section class="panel">
<label for="language">Language</label>
<select id="language">OPTIONS</select>
<a class="download" id="download" href="downloads/authentic-ai-en.zip" download>Download ZIP</a>
</section>
<h2>Install</h2>
<p>Extract the ZIP into your agent's skills directory. The resulting path should end in
<code>authentic-ai/SKILL.md</code>. For example, use <code>~/.agents/skills/</code> for Codex
or <code>~/.claude/skills/</code> for Claude Code.</p>
<p>See the <a href="https://github.com/nhatminh0815/Original-Writer#install">installation guide</a>
for Gemini CLI, GitHub Copilot and Cursor.</p>
<details><summary>All direct download links</summary><ul>LINKS</ul></details>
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
</script></main></body></html>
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
