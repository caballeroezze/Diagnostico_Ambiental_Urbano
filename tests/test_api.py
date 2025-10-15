import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/health")
    assert r.status_code == 200
    assert r.json().get("status") == "ok"


@pytest.mark.asyncio
async def test_diagnostico_endpoint():
    payload = {
        "olor_molesto": 10,
        "ruido": 76,
        "residuos_expuestos": 20,
        "humedad_ambiente": 30,
        "calidad_agua": 10,
        "vegetacion_escasa": 20,
        "transito_intenso": 72,
        "polvo_particulado": 10,
        "inundabilidad": 10,
    }
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/diagnostico", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert set(["nivel_riesgo", "score", "reglas_disparadas", "causas", "alertas"]) <= set(data.keys())

