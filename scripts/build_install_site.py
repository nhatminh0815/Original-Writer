"""Build a static GitHub Pages language picker and its downloadable skill ZIPs."""
import argparse
import html
import json
import re
from pathlib import Path
import shutil

from package_skill import LANGUAGES, ROOT, STARTER_LANGUAGES, package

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


ENGLISH_NAMES = {
    "en": "English",
    "bg": "Bulgarian",
    "hr": "Croatian",
    "cs": "Czech",
    "da": "Danish",
    "nl": "Dutch",
    "et": "Estonian",
    "fi": "Finnish",
    "fr": "French",
    "de": "German",
    "el": "Greek",
    "hu": "Hungarian",
    "ga": "Irish",
    "it": "Italian",
    "lv": "Latvian",
    "lt": "Lithuanian",
    "mt": "Maltese",
    "pl": "Polish",
    "pt": "Portuguese",
    "ro": "Romanian",
    "sk": "Slovak",
    "sl": "Slovenian",
    "es": "Spanish",
    "sv": "Swedish",
    "hi": "Hindi",
    "ar": "Arabic",
    "zh-cn": "Simplified Chinese Mandarin",
    "ja": "Japanese",
    "vi": "Vietnamese",
    "ko": "Korean",
    "zh-tw": "Traditional Chinese Mandarin",
    "th": "Thai",
    "id": "Indonesian",
    "ms": "Malay",
    "fil": "Filipino Tagalog",
    "bn": "Bengali Bangla",
    "ur": "Urdu",
    "fa": "Persian Farsi",
    "tr": "Turkish",
    "he": "Hebrew",
    "ta": "Tamil",
    "te": "Telugu",
    "ne": "Nepali",
    "si": "Sinhala Sinhalese",
    "km": "Khmer Cambodian",
    "lo": "Lao Laotian",
    "my": "Burmese Myanmar",
    "mn": "Mongolian",
    "kk": "Kazakh",
    "uz": "Uzbek",
    "ky": "Kyrgyz",
    "tg": "Tajik",
    "tk": "Turkmen",
    "az": "Azerbaijani",
    "hy": "Armenian",
    "ka": "Georgian",
    "ru": "Russian",
    "ps": "Pashto",
    "mr": "Marathi",
    "gu": "Gujarati",
    "kn": "Kannada",
    "ml": "Malayalam",
    "pa": "Punjabi Gurmukhi",
    "or": "Odia Oriya",
    "as": "Assamese",
    "tet": "Tetum",
    "sd": "Sindhi",
    "ku": "Kurdish Kurmanji",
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


def language_icon(code: str) -> str:
    country = COUNTRIES[code].lower()
    for suffix in ("png", "svg"):
        path = f"{country}.{suffix}"
        if (ROOT / "assets/flags" / path).is_file():
            return path
    raise ValueError(f"Missing representative flag for {code}")


def build(output: Path) -> None:
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output directory must be empty: {output}")
    output.mkdir(parents=True, exist_ok=True)
    downloads = output / "downloads"
    downloads.mkdir()
    for language in LANGUAGES:
        package(downloads / f"authentic-ai-{language}.zip", language)
    shutil.copyfile(ROOT / "website/logo.png", output / "logo.png")
    shutil.copytree(ROOT / "assets/flags", output / "flags")
    # Regional English display choices share the one existing English ZIP.
    picker_codes = ("en-us", *LANGUAGES)
    def display_name(code):
        return {"en-us": "English (US)", "en": "English (UK)"}.get(code, ENGLISH_NAMES.get(code))
    def picker_flag(code):
        return "us.svg" if code == "en-us" else language_icon(code)
    options = "\n".join(
        f'<option value="{code}">{html.escape(display_name(code))}</option>' for code in picker_codes
    )
    choices = "\n".join(
        f'<button type="button" class="language-option" data-code="{code}" '
        f'data-name="{html.escape(NAMES.get(code, "English"), quote=True)}" data-search="{html.escape(ENGLISH_NAMES.get(code, "English US American"), quote=True)}" data-starter="{str(code in STARTER_LANGUAGES).lower()}">'
        f'<span class="language-label"><img class="flag" src="flags/{picker_flag(code)}" alt="" width="24" height="18" loading="lazy"> <span dir="auto">{html.escape(display_name(code))}</span></span>'
        f'<span>{code.upper() if code != "en" else "EN-UK"}</span></button>' for code in picker_codes
    )
    links = "\n".join(
        f'<li><a href="downloads/authentic-ai-{code}.zip" data-code="{code}" download>'
        f'<img class="flag" src="flags/{language_icon(code)}" alt="" width="24" height="18" loading="lazy"> <span dir="auto">{html.escape(display_name(code))}</span></a></li>' for code in LANGUAGES
    )
    # Keep presentation sources separate from the installable skill package.
    site = ROOT / "website"
    page = (site / "index.html").read_text(encoding="utf-8")
    page = page.replace("OPTIONS", options).replace("LINKS", links).replace("CHOICES", choices)
    page = page.replace("LANGUAGE_COUNT", str(len(LANGUAGES)))
    (output / "index.html").write_text(page, encoding="utf-8")
    for filename in ("styles.css", "theme.js", "i18n.js", "app.js", "robots.txt", "sitemap.xml"):
        shutil.copyfile(site / filename, output / filename)
    translation_dir = output / "i18n"
    translation_dir.mkdir()
    source = json.loads((site / "i18n/en.json").read_text(encoding="utf-8"))
    for code in LANGUAGES:
        file = site / "i18n" / f"{code}.json"
        data = json.loads(file.read_text(encoding="utf-8"))
        if set(data) != set(source) or any(not isinstance(value, str) or not value.strip() for value in data.values()):
            raise ValueError(f"Incomplete website translation: {code}")
        if any(set(re.findall(r"\{(name|text)\}", key)) != set(re.findall(r"\{(name|text)\}", value)) for key, value in data.items()):
            raise ValueError(f"Missing website translation placeholder: {code}")
        (translation_dir / file.name).write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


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
