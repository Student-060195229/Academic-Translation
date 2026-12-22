"""Helper loader untuk konfigurasi runtime chatgpt-plugin."""

from pathlib import Path
from typing import Any

import yaml


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG_PATH = PROJECT_ROOT / "chatgpt-plugin" / "config" / "params.yaml"


def load_params(config_path: Path | None = None) -> dict[str, Any]:
    """Memuat parameter runtime dari file YAML tanpa menyimpan kredensial."""
    path = Path(config_path) if config_path is not None else DEFAULT_CONFIG_PATH
    if not path.is_file():
        raise FileNotFoundError(f"File konfigurasi runtime tidak ditemukan: {path}")

    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Konfigurasi runtime harus berupa pemetaan YAML: {path}")
    return data
