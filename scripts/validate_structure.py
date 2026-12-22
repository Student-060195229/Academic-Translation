#!/usr/bin/env python3
"""Validasi read-only struktur repository, manifest, sumber, dan paket distribusi."""

import json
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

try:
    import yaml
except ImportError:
    yaml = None


ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []


def error(location: str, reason: str) -> None:
    errors.append(f"{location}: {reason}")


def require_file(relative: str) -> Path | None:
    path = ROOT / relative
    if not path.is_file():
        error(relative, "file wajib tidak ditemukan")
        return None
    return path


def read_json(relative: str) -> dict | None:
    path = require_file(relative)
    if path is None:
        return None
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        error(relative, f"JSON tidak valid: {exc}")
        return None
    if not isinstance(value, dict):
        error(relative, "manifest JSON harus berupa objek")
        return None
    return value


def read_yaml(relative: str) -> dict | None:
    path = require_file(relative)
    if path is None:
        return None
    if yaml is None:
        error(relative, "PyYAML tidak tersedia; instal requirements-dev")
        return None
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        error(relative, f"YAML tidak valid: {exc}")
        return None
    if not isinstance(value, dict):
        error(relative, "YAML skill harus berupa pemetaan")
        return None
    return value


def split_frontmatter(relative: str) -> str | None:
    path = require_file(relative)
    if path is None:
        return None
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        error(relative, "frontmatter YAML harus ada dan dimulai pada baris pertama")
        return None
    closing = text.find("\n---\n", 4)
    if closing == -1:
        error(relative, "blok frontmatter YAML tidak ditutup dengan benar")
        return None
    block = text[4:closing]
    if yaml is None:
        error(relative, "PyYAML tidak tersedia; instal requirements-dev")
        return None
    try:
        metadata = yaml.safe_load(block)
    except yaml.YAMLError as exc:
        error(relative, f"frontmatter YAML tidak valid: {exc}")
        return None
    if not isinstance(metadata, dict):
        error(relative, "frontmatter YAML harus berupa pemetaan")
        return None
    if not metadata.get("name") or not metadata.get("description"):
        error(relative, "frontmatter wajib memiliki name dan description")
    return text[closing + 5:].strip()


def validate_archive(relative: str, required: dict[str, str], optional: bool = False) -> None:
    path = ROOT / relative
    if not path.is_file():
        if not optional:
            error(relative, "arsip distribusi tidak ditemukan")
        return
    try:
        with ZipFile(path) as archive:
            names = set(archive.namelist())
            for archive_name, source_name in required.items():
                if archive_name not in names:
                    error(relative, f"isi arsip kehilangan {archive_name}")
                    continue
                source = ROOT / source_name
                if source.is_file() and archive.read(archive_name) != source.read_bytes():
                    error(relative, f"{archive_name} tidak sesuai dengan sumber terbaru")
    except (BadZipFile, OSError) as exc:
        error(relative, f"arsip ZIP tidak valid: {exc}")


required_files = (
    "SKILL.md",
    "CHECK.md",
    "Rules-SKILL.yaml",
    "Rules-CHECK.yaml",
    "Program.py",
    "arabic-translation/SKILL.md",
    "arabic-translation/README.md",
    "translation-checking/SKILL.md",
    "translation-checking/README.md",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    "chatgpt-plugin/app/config.py",
    "chatgpt-plugin/app/main.py",
    "chatgpt-plugin/config/params.yaml",
    "chatgpt-plugin/openapi.yaml",
    "chatgpt-plugin/requirements.lock",
    "chatgpt-plugin/requirements-dev.lock",
)
for required_file in required_files:
    require_file(required_file)

skill_rules = read_yaml("Rules-SKILL.yaml")
check_rules = read_yaml("Rules-CHECK.yaml")
if skill_rules:
    for key in ("name", "primary_method", "priority_order", "workflow", "final_standard"):
        if key not in skill_rules:
            error("Rules-SKILL.yaml", f"kunci wajib hilang: {key}")
if check_rules:
    for key in ("name", "primary_method", "priority_order", "workflow", "final_standard"):
        if key not in check_rules:
            error("Rules-CHECK.yaml", f"kunci wajib hilang: {key}")

plugin_params = read_yaml("chatgpt-plugin/config/params.yaml")
if plugin_params:
    for key in ("service", "encoding", "paths", "documents", "openapi", "env"):
        if key not in plugin_params:
            error("chatgpt-plugin/config/params.yaml", f"kunci wajib hilang: {key}")

arabic_core = split_frontmatter("arabic-translation/SKILL.md")
checking_core = split_frontmatter("translation-checking/SKILL.md")
if arabic_core is not None:
    root_skill = require_file("SKILL.md")
    if root_skill and arabic_core != root_skill.read_text(encoding="utf-8").strip():
        error("arabic-translation/SKILL.md", "isi inti berbeda dari SKILL.md root")
if checking_core is not None:
    root_check = require_file("CHECK.md")
    if root_check:
        check_package = require_file("translation-checking/SKILL.md")
        if check_package and checking_core != split_frontmatter("CHECK.md"):
            error("translation-checking/SKILL.md", "isi paket berbeda dari CHECK.md")

plugin = read_json(".claude-plugin/plugin.json")
marketplace = read_json(".claude-plugin/marketplace.json")
expected_skills = ["./arabic-translation", "./translation-checking"]
for relative, manifest in ((".claude-plugin/plugin.json", plugin), (".claude-plugin/marketplace.json", marketplace)):
    if manifest is None:
        continue
    if manifest.get("version") and manifest["version"] != "2.2.0":
        error(relative, "versi manifest harus 2.2.0")
if plugin:
    if plugin.get("version") != "2.2.0":
        error(".claude-plugin/plugin.json", "versi plugin harus 2.2.0")
    if plugin.get("skills") != expected_skills:
        error(".claude-plugin/plugin.json", f"registrasi skill harus {expected_skills}")
if marketplace:
    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        error(".claude-plugin/marketplace.json", "plugins harus berisi minimal satu entri")
    else:
        entry = plugins[0]
        if entry.get("version") != "2.2.0":
            error(".claude-plugin/marketplace.json", "versi plugin marketplace harus 2.2.0")
        if entry.get("skills") != expected_skills:
            error(".claude-plugin/marketplace.json", f"registrasi skill harus {expected_skills}")

main_path = require_file("chatgpt-plugin/app/main.py")
openapi_path = require_file("chatgpt-plugin/openapi.yaml")
if main_path:
    main_text = main_path.read_text(encoding="utf-8")
    for endpoint in (
        '@app.get("/healthz"', '@app.get("/skill"', '@app.get("/rules"',
        '@app.get("/translation-checking"', '"/translation-checking/rules"',
    ):
        if endpoint not in main_text:
            error("chatgpt-plugin/app/main.py", f"endpoint hilang: {endpoint}")
if openapi_path:
    openapi_text = openapi_path.read_text(encoding="utf-8")
    for path in (
        "/healthz:", "/skill:", "/rules:", "/translation-checking:",
        "/translation-checking/rules:",
    ):
        if path not in openapi_text:
            error("chatgpt-plugin/openapi.yaml", f"path OpenAPI hilang: {path}")

validate_archive(
    "dist/Academic-Translation-ChatGPT-Plugin.zip",
    {
        "SKILL.md": "SKILL.md",
        "CHECK.md": "CHECK.md",
        "Rules-SKILL.yaml": "Rules-SKILL.yaml",
        "Rules-CHECK.yaml": "Rules-CHECK.yaml",
        "chatgpt-plugin/app/config.py": "chatgpt-plugin/app/config.py",
        "chatgpt-plugin/app/main.py": "chatgpt-plugin/app/main.py",
        "chatgpt-plugin/config/params.yaml": "chatgpt-plugin/config/params.yaml",
        "chatgpt-plugin/openapi.yaml": "chatgpt-plugin/openapi.yaml",
        "chatgpt-plugin/requirements.lock": "chatgpt-plugin/requirements.lock",
        "chatgpt-plugin/requirements-dev.lock": "chatgpt-plugin/requirements-dev.lock",
    },
)
validate_archive(
    "dist/arabic-translation.zip",
    {"arabic-translation/SKILL.md": "arabic-translation/SKILL.md"},
    optional=True,
)
validate_archive(
    "dist/translation-checking.zip",
    {"translation-checking/SKILL.md": "translation-checking/SKILL.md"},
    optional=True,
)

if errors:
    print("Validasi struktur gagal:", file=sys.stderr)
    for message in errors:
        print(f"- {message}", file=sys.stderr)
    raise SystemExit(1)

print("Validasi struktur berhasil.")
