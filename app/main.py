from fastapi import FastAPI

from .api.v1 import router as api_router
from .core.config import get_settings
from .engine.rules import load_rules


app = FastAPI(title="{{ cookiecutter.project_name }}")


@app.on_event("startup")
def _startup_load_rules() -> None:
    settings = get_settings()
    app.state.rules_cfg = load_rules(settings.rules_path)


app.include_router(api_router)


@app.get("/")
def root() -> dict:
    return {"service": "{{ cookiecutter.project_name }}"}


