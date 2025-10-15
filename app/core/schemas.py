from typing import Literal, List

from pydantic import BaseModel, Field


class Indicadores(BaseModel):
    olor_molesto: float = Field(ge=0, le=100)
    ruido: float = Field(ge=0, le=100)
    residuos_expuestos: float = Field(ge=0, le=100)
    humedad_ambiente: float = Field(ge=0, le=100)
    calidad_agua: float = Field(ge=0, le=100)
    vegetacion_escasa: float = Field(ge=0, le=100)
    transito_intenso: float = Field(ge=0, le=100)
    polvo_particulado: float = Field(ge=0, le=100)
    inundabilidad: float = Field(ge=0, le=100)


class DiagnosticoResponse(BaseModel):
    nivel_riesgo: Literal["bajo", "medio", "alto"]
    score: int
    reglas_disparadas: List[str]
    causas: List[str]
    alertas: List[str]

