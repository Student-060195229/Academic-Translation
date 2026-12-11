import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "dist" / "Academic-Translation-ChatGPT-Plugin.zip"
EXCLUDED_PARTS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    "dist",
    "venv",
}


def create_archive(root: Path, output: Path) -> Path:
    root = root.resolve()
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for path in sorted(root.rglob("*")):
            if (
                not path.is_file()
                or path.resolve() == output
                or EXCLUDED_PARTS.intersection(path.relative_to(root).parts)
                or path.suffix in {".pyc", ".pyo"}
            ):
                continue
            archive.write(path, path.relative_to(root).as_posix())

    return output


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Package the current Academic Translation repository as a ZIP."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"ZIP output path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()
    output = create_archive(ROOT, args.output)
    print(f"Created {output}")


if __name__ == "__main__":
    main()
