"""Build a portable Agent Skills ZIP without private drafts or repository metadata."""
import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md",
    "LICENSE",
    "PERSONAL-INSTRUCTIONS.md",
    "references/patterns.md",
    "references/english-editorial.md",
    "references/human-patterns.md",
    "references/feedback-quality.md",
    "references/voice-samples.md",
    "scripts/analyze_metrics.py",
    "scripts/document_context.py",
    "scripts/check_citations.py",
    "scripts/check_revision.py",
    "scripts/english_review.py",
    "scripts/evidence_gate.py",
    "scripts/guarded_writer.py",
    "scripts/inspect_unicode.py",
    "references/evidence-and-revision.md",
    "assets/original-writer-banner.png",
    "assets/original-writer-logo.png",
)
LANGUAGES = ("en", "bg", "hr", "cs", "da", "nl", "et", "fi", "fr", "de", "el",
             "hu", "ga", "it", "lv", "lt", "mt", "pl", "pt", "ro", "sk", "sl",
             "es", "sv", "hi", "ar", "zh-cn", "ja", "vi")
# New locales have translated entrypoints and quickstarts, with shared English references.
STARTER_LANGUAGES = (
    "ko", "zh-tw", "th", "id", "ms", "fil", "bn", "ur", "fa", "tr",
    "he", "ta", "te", "ne", "si", "km", "lo", "my", "mn", "kk",
    "uz", "ky", "tg", "tk", "az", "hy", "ka", "ru", "ps", "mr",
    "gu", "kn", "ml", "pa", "or", "as", "tet", "sd", "ku",
)
LANGUAGES += STARTER_LANGUAGES
REPOSITORY = "https://github.com/nhatminh0815/Original-Writer/blob/main/"


def bundled_readme(language: str) -> str:
    if language not in LANGUAGES:
        raise ValueError(f"Unsupported language: {language}")
    code = {"zh-cn": "zh-CN", "zh-tw": "zh-TW"}.get(language, language)
    path = ROOT / ("README.md" if code == "en" else f"docs/readmes/README.{code}.md")
    if path.is_symlink() or not path.is_file() or ROOT not in path.resolve().parents:
        raise ValueError(f"Missing or unsafe README: {path}")
    text = path.read_text(encoding="utf-8")
    text, count = re.subn(r"<details>\s*<summary>.*?</summary>.*?</details>\s*",
                          "", text, count=1, flags=re.S)
    if count != 1:
        raise ValueError(f"Missing language menu in {path}")
    if language != "en":
        # Rebase repository-relative links from docs/readmes to the bundle root.
        text = text.replace("](../../", "](").replace('src="../../', 'src="')

    # Repository-only links remain useful after installation.
    def local_link(match: re.Match) -> str:
        target = match.group(1)
        if target.startswith(("https://", "http://", "#")):
            return match.group()
        file_path = target.split("#", 1)[0]
        if file_path in FILES:
            return match.group()
        return f"]({REPOSITORY}{target})"

    text = re.sub(r"\]\(([^)]+)\)", local_link, text)
    text = text.replace("python3 scripts/analyze_metrics.py tests/sample_ai_2026.md",
                        "python3 scripts/analyze_metrics.py draft.md")
    text = text.replace("python3 scripts/analyze_metrics.py tests/sample_human.md",
                        "python3 scripts/analyze_metrics.py -")
    return text


def package(output: Path, language: str = "en") -> None:
    readme = bundled_readme(language)
    sources = [ROOT / name for name in FILES]
    for source in sources:
        if source.is_symlink() or not source.is_file() or ROOT not in source.resolve().parents:
            raise ValueError(f"Missing or unsafe package file: {source}")
    localized = {}
    localized_reference = None
    if language != "en":
        folder = ROOT / "locales" / language
        localized = {"SKILL.md": folder / "skill.txt"}
        if language not in STARTER_LANGUAGES:
            localized_reference = folder / "workflow-reference.md"
            if localized_reference.is_symlink() or not localized_reference.is_file() or ROOT not in localized_reference.resolve().parents:
                raise ValueError(f"Missing or unsafe localized guidance: {localized_reference}")
            for name in ("patterns.md", "human-patterns.md", "voice-samples.md"):
                localized[f"references/{name}"] = folder / name
        for source in localized.values():
            if source.is_symlink() or not source.is_file() or ROOT not in source.resolve().parents:
                raise ValueError(f"Missing or unsafe translation: {source}")
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for name, source in zip(FILES, sources):
            archive.write(localized.get(name, source), f"authentic-ai/{name}")
        if localized_reference is not None:
            archive.write(localized_reference, "authentic-ai/references/localized-workflow.md")
        archive.writestr("authentic-ai/README.md", readme)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=Path("authentic-ai.zip"))
    parser.add_argument("--language", type=str.lower, choices=LANGUAGES, default="en",
                        help="Skill and README language code (default: en)")
    args = parser.parse_args()
    try:
        package(args.output, args.language)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
