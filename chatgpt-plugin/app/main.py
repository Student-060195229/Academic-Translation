import json
import os
from pathlib import Path
from urllib.parse import urlparse

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, Response


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SKILL_PATH = PROJECT_ROOT / "SKILL.md"
TRANSLATION_CHECKING_PATH = PROJECT_ROOT / "CHECK.md"
RULES_PATH = PROJECT_ROOT / "Rules-SKILL.yaml"
TRANSLATION_CHECKING_RULES_PATH = PROJECT_ROOT / "Rules-CHECK.yaml"
OPENAPI_PATH = PROJECT_ROOT / "chatgpt-plugin" / "openapi.yaml"
MANIFEST_TEMPLATE_PATH = (
    PROJECT_ROOT / "chatgpt-plugin" / "ai-plugin.json.template"
)

app = FastAPI(
    title="Academic Translation API",
    description=(
        "Read-only endpoints for the Arabic Translation and Translation "
        "checking skills. The API provides instructions and rules; it does "
        "not translate or check content."
    ),
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


def _read_source(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read required source file: {path.name}",
        ) from exc


def _public_base_url() -> str:
    configured_url = os.getenv("PLUGIN_BASE_URL", "").strip()
    parsed_url = urlparse(configured_url)
    if (
        parsed_url.scheme != "https"
        or not parsed_url.netloc
        or parsed_url.path not in ("", "/")
        or parsed_url.query
        or parsed_url.fragment
    ):
        raise HTTPException(
            status_code=503,
            detail=(
                "PLUGIN_BASE_URL must be the public HTTPS origin of this API "
                "(for example, https://translation.example.org)."
            ),
        )
    return configured_url.rstrip("/")


@app.get("/healthz", operation_id="healthCheck")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/skill", operation_id="getTranslationSkill")
def get_skill() -> dict[str, str]:
    return {
        "name": "Arabic Translation",
        "language": "id",
        "content": _read_source(SKILL_PATH),
    }


@app.get("/translation-checking", operation_id="getTranslationCheckingSkill")
def get_translation_checking_skill() -> dict[str, str]:
    return {
        "name": "Translation checking",
        "language": "id",
        "content": _read_source(TRANSLATION_CHECKING_PATH),
    }


@app.get(
    "/translation-checking/rules",
    operation_id="getTranslationCheckingRules",
)
def get_translation_checking_rules() -> dict[str, str]:
    return {
        "name": "Rules-CHECK.yaml",
        "content": _read_source(TRANSLATION_CHECKING_RULES_PATH),
    }


@app.get("/rules", operation_id="getTranslationRules")
def get_rules() -> dict[str, str]:
    return {
        "name": "Rules-SKILL.yaml",
        "content": _read_source(RULES_PATH),
    }


@app.get("/openapi.yaml", include_in_schema=False)
def get_openapi_yaml() -> Response:
    base_url = _public_base_url()
    content = _read_source(OPENAPI_PATH).replace(
        "https://YOUR_PUBLIC_DOMAIN", base_url
    )
    if "YOUR_PUBLIC_DOMAIN" in content:
        raise HTTPException(
            status_code=500,
            detail="OpenAPI schema contains an unresolved public URL placeholder.",
        )
    return Response(content=content, media_type="application/yaml")


@app.get("/.well-known/ai-plugin.json", include_in_schema=False)
def get_plugin_manifest() -> JSONResponse:
    base_url = _public_base_url()
    contact_email = os.getenv("PLUGIN_CONTACT_EMAIL", "").strip()
    if not contact_email:
        raise HTTPException(
            status_code=503,
            detail="PLUGIN_CONTACT_EMAIL must be configured for the plugin manifest.",
        )

    try:
        manifest = json.loads(_read_source(MANIFEST_TEMPLATE_PATH))
    except json.JSONDecodeError as exc:
        raise HTTPException(
            status_code=500, detail="Plugin manifest template is not valid JSON."
        ) from exc

    manifest["api"]["url"] = f"{base_url}/openapi.yaml"
    manifest["contact_email"] = contact_email
    return JSONResponse(manifest)
