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

    source_files = [
        "SKILL.md",
        "CHECK.md",
        "Rules-SKILL.yaml",
        "Rules-CHECK.yaml",
        "chatgpt-plugin/ai-plugin.json.template",
        "chatgpt-plugin/openapi.yaml",
        "chatgpt-plugin/app/config.py",
        "chatgpt-plugin/app/main.py",
        "chatgpt-plugin/config/params.yaml",
        "chatgpt-plugin/README.md",
        "chatgpt-plugin/requirements.txt",
        "chatgpt-plugin/requirements.lock",
        "chatgpt-plugin/requirements-dev.txt",
        "chatgpt-plugin/requirements-dev.lock",
        "chatgpt-plugin/Dockerfile",
    ]

    with ZipFile(output, "w", compression=ZIP_DEFLATED) as archive:
        for relative in source_files:
            path = root / relative
            if not path.is_file():
                raise FileNotFoundError(f"File sumber paket ChatGPT tidak ditemukan: {relative}")
            archive.write(path, relative)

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
