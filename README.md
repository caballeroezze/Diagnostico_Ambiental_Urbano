{{ cookiecutter.project_name }}

Descripción: {{ cookiecutter.description }}

## Requisitos
- Python {{ cookiecutter.python_version }}

## Instalación rápida
```bash
python -m venv .venv
source .venv/bin/activate  # en Windows: .venv\Scripts\activate
pip install -U pip
pip install -e .
```

## Ejecutar en modo desarrollo
```bash
uvicorn app.main:app --reload
# abrir http://localhost:8000/docs
```

## Variables de entorno
Copiar `.env.example` a `.env` si desea personalizar rutas.

## Ejemplo de request
```bash
curl -X POST "http://localhost:8000/diagnostico" \
  -H "Content-Type: application/json" \
  -d '{
  "olor_molesto": 20,
  "ruido": 75,
  "residuos_expuestos": 40,
  "humedad_ambiente": 30,
  "calidad_agua": 10,
  "vegetacion_escasa": 20,
  "transito_intenso": 70,
  "polvo_particulado": 10,
  "inundabilidad": 10
}'
```

## Tests
```bash
pytest
```


