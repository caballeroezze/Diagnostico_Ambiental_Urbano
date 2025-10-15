from typing import List

from fastapi import APIRouter, Request

from ..core.schemas import Indicadores, DiagnosticoResponse
from ..core.config import get_settings
from ..engine.inference import evaluate, level_from_score
from ..engine.rules import load_rules


router = APIRouter(prefix="")


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.post("/diagnostico", response_model=DiagnosticoResponse)
def diagnostico(payload: Indicadores, request: Request) -> DiagnosticoResponse:
    cfg = getattr(request.app.state, "rules_cfg", None)
    if cfg is None:
        # Carga perezosa si el startup no se ejecutó (p.ej. en ciertos runners de test)
        settings = get_settings()
        cfg = load_rules(settings.rules_path)
        request.app.state.rules_cfg = cfg

    score, fired, causes = evaluate(payload.model_dump(), cfg)
    level = level_from_score(score, cfg["scoring"])

    # Construcción de alertas a partir de causas
    alertas: List[str] = []
    seen = set()
    for cause in sorted(causes):
        for alert in cfg.get("alerts", {}).get(cause, []):
            if alert not in seen:
                seen.add(alert)
                alertas.append(alert)

    return DiagnosticoResponse(
        nivel_riesgo=level,
        score=score,
        reglas_disparadas=fired,
        causas=sorted(list(causes)),
        alertas=alertas,
    )

