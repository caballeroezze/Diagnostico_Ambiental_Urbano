from app.engine.inference import evaluate, level_from_score
from app.engine.rules import load_rules
from app.core.config import get_settings


def _base_ind():
    return dict(
        olor_molesto=10,
        ruido=10,
        residuos_expuestos=10,
        humedad_ambiente=10,
        calidad_agua=10,
        vegetacion_escasa=10,
        transito_intenso=10,
        polvo_particulado=10,
        inundabilidad=10,
    )


def test_bajo():
    settings = get_settings()
    cfg = load_rules(settings.rules_path)
    ind = _base_ind()
    score, fired, causes = evaluate(ind, cfg)
    level = level_from_score(score, cfg["scoring"])
    assert level == "bajo"


def test_medio():
    settings = get_settings()
    cfg = load_rules(settings.rules_path)
    ind = _base_ind()
    ind.update(ruido=76, transito_intenso=72)  # R2 = 20
    score, fired, causes = evaluate(ind, cfg)
    level = level_from_score(score, cfg["scoring"])
    assert score >= 20
    assert level in ("medio", "alto")


def test_alto():
    settings = get_settings()
    cfg = load_rules(settings.rules_path)
    ind = _base_ind()
    ind.update(ruido=80, transito_intenso=80)  # R2 = 20
    ind.update(olor_molesto=80, residuos_expuestos=80)  # R1=25 y R6=25
    score, fired, causes = evaluate(ind, cfg)
    level = level_from_score(score, cfg["scoring"])
    assert score >= 70
    assert level == "alto"

