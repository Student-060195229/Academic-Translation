#!/usr/bin/env python3
"""Bangun ZIP mandiri untuk masing-masing skill."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
DIST_DIR = ROOT / "dist"
PACKAGES = (
    ("arabic-translation", "arabic-translation"),
    ("translation-checking", "translation-checking"),
)


def create_skill_archive(root: Path, package_name: str, output: Path) -> Path:
    source_dir = root / package_name
    skill_file = source_dir / "SKILL.md"
    if not skill_file.is_file():
        raise FileNotFoundError(f"File paket skill tidak ditemukan: {skill_file}")

    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in sorted(source_dir.rglob("*")):
            if path.is_file() and path.suffix not in {".pyc", ".pyo"}:
                archive.write(path, f"{package_name}/{path.relative_to(source_dir).as_posix()}")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description="Package each skill into a standalone ZIP.")
    parser.add_argument("--dist", type=Path, default=DIST_DIR)
    args = parser.parse_args()

    for package_name, directory_name in PACKAGES:
        output = args.dist / f"{package_name}.zip"
        created = create_skill_archive(ROOT, directory_name, output)
        print(f"Created {created}")


if __name__ == "__main__":
    main()
