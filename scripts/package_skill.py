"""Build a portable Agent Skills ZIP without private drafts or repository metadata."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "SKILL.md",
    "LICENSE",
    "references/patterns.md",
    "references/human-patterns.md",
    "references/voice-samples.md",
    "scripts/analyze_metrics.py",
)


def package(output: Path) -> None:
    sources = [ROOT / name for name in FILES]
    for source in sources:
        if source.is_symlink() or not source.is_file() or ROOT not in source.resolve().parents:
            raise ValueError(f"Missing or unsafe package file: {source}")
    with ZipFile(output, "x", compression=ZIP_DEFLATED) as archive:
        for name, source in zip(FILES, sources):
            archive.write(source, f"authentic-ai/{name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=Path("authentic-ai.zip"))
    args = parser.parse_args()
    try:
        package(args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Packaging failed: {error}\n")


if __name__ == "__main__":
    main()
