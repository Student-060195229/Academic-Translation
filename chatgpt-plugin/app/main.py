import json
import os
from pathlib import Path
from urllib.parse import urlparse

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, Response

from config import PROJECT_ROOT, load_params


PARAMS = load_params()
SERVICE_CONFIG = PARAMS["service"]
PATHS_CONFIG = PARAMS["paths"]
DOCUMENTS_CONFIG = PARAMS["documents"]
OPENAPI_CONFIG = PARAMS["openapi"]
ENV_CONFIG = PARAMS["env"]
ENCODING = PARAMS["encoding"]

SKILL_PATH = PROJECT_ROOT / PATHS_CONFIG["skill"]
TRANSLATION_CHECKING_PATH = PROJECT_ROOT / PATHS_CONFIG["translation_checking"]
RULES_PATH = PROJECT_ROOT / PATHS_CONFIG["rules"]
TRANSLATION_CHECKING_RULES_PATH = (
    PROJECT_ROOT / PATHS_CONFIG["translation_checking_rules"]
)
OPENAPI_PATH = PROJECT_ROOT / PATHS_CONFIG["openapi"]
MANIFEST_TEMPLATE_PATH = PROJECT_ROOT / PATHS_CONFIG["manifest_template"]

app = FastAPI(
    title=SERVICE_CONFIG["title"],
    description=SERVICE_CONFIG["description"],
    version=SERVICE_CONFIG["version"],
    docs_url=SERVICE_CONFIG["docs_url"],
    redoc_url=SERVICE_CONFIG["redoc_url"],
    openapi_url=SERVICE_CONFIG["openapi_url"],
)


def _read_source(path: Path) -> str:
    try:
        return path.read_text(encoding=ENCODING)
    except OSError as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read required source file: {path.name}",
        ) from exc


def _public_base_url() -> str:
    base_url_env = ENV_CONFIG["base_url"]
    configured_url = os.getenv(base_url_env, "").strip()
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
                f"{base_url_env} must be the public HTTPS origin of this API "
                "(for example, https://translation.example.org)."
            ),
        )
    return configured_url.rstrip("/")


@app.get("/healthz", operation_id="healthCheck")
def health_check() -> dict[str, str]:
    return {"status": SERVICE_CONFIG["health_status"]}


@app.get("/skill", operation_id="getTranslationSkill")
def get_skill() -> dict[str, str]:
    doc = DOCUMENTS_CONFIG["skill"]
    return {
        "name": doc["name"],
        "language": doc["language"],
        "content": _read_source(SKILL_PATH),
    }


@app.get("/translation-checking", operation_id="getTranslationCheckingSkill")
def get_translation_checking_skill() -> dict[str, str]:
    doc = DOCUMENTS_CONFIG["translation_checking"]
    return {
        "name": doc["name"],
        "language": doc["language"],
        "content": _read_source(TRANSLATION_CHECKING_PATH),
    }


@app.get(
    "/translation-checking/rules",
    operation_id="getTranslationCheckingRules",
)
def get_translation_checking_rules() -> dict[str, str]:
    doc = DOCUMENTS_CONFIG["translation_checking_rules"]
    return {
        "name": doc["name"],
        "content": _read_source(TRANSLATION_CHECKING_RULES_PATH),
    }


@app.get("/rules", operation_id="getTranslationRules")
def get_rules() -> dict[str, str]:
    doc = DOCUMENTS_CONFIG["rules"]
    return {
        "name": doc["name"],
        "content": _read_source(RULES_PATH),
    }


@app.get("/openapi.yaml", include_in_schema=False)
def get_openapi_yaml() -> Response:
    base_url = _public_base_url()
    placeholder_url = OPENAPI_CONFIG["placeholder_url"]
    placeholder_token = OPENAPI_CONFIG["placeholder_token"]
    content = _read_source(OPENAPI_PATH).replace(placeholder_url, base_url)
    if placeholder_token in content:
        raise HTTPException(
            status_code=500,
            detail="OpenAPI schema contains an unresolved public URL placeholder.",
        )
    return Response(content=content, media_type="application/yaml")


@app.get("/.well-known/ai-plugin.json", include_in_schema=False)
def get_plugin_manifest() -> JSONResponse:
    base_url = _public_base_url()
    contact_email_env = ENV_CONFIG["contact_email"]
    contact_email = os.getenv(contact_email_env, "").strip()
    if not contact_email:
        raise HTTPException(
            status_code=503,
            detail=(
                f"{contact_email_env} must be configured for the plugin manifest."
            ),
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

