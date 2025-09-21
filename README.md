# Sistema Académico (nota1, nota2, nota3) 🎓

Esta versión usa **tres campos separados** por alumno: `nota1`, `nota2`, `nota3`.
La API calcula el **promedio**, devuelve **nombre, apellido, DNI, edad y promedio**,
y ordena de **mayor a menor**.

## Endpoints
- `GET /` → health.
- `POST /estudiantes` → Body JSON con alumnos (nota1, nota2, nota3).

## Ejemplo de Body
```json
{
  "estudiantes": [
    {"nombre":"Ana","apellido":"Garcia","dni":"123","edad":20,"nota1":9,"nota2":8,"nota3":10},
    {"nombre":"Luis","apellido":"Perez","dni":"456","edad":22,"nota1":6,"nota2":7,"nota3":5},
    {"nombre":"Marta","apellido":"Lopez","dni":"789","edad":21,"nota1":10,"nota2":9,"nota3":9}
  ]
}
```

## Respuesta esperada
```json
[
  {"nombre":"Marta","apellido":"Lopez","dni":"789","edad":21,"promedio":9.33},
  {"nombre":"Ana","apellido":"Garcia","dni":"123","edad":20,"promedio":9.0},
  {"nombre":"Luis","apellido":"Perez","dni":"456","edad":22,"promedio":6.0}
]
```

## Uso local
```bash
pip install -r requirements.txt
pytest -q
python app.py
```
Probar:
```bash
curl -X POST http://127.0.0.1:5000/estudiantes \  -H "Content-Type: application/json" \  -d @sample_request.json
```

## Despliegue (Render/Heroku)
- Build: `pip install -r requirements.txt`
- Start: `gunicorn app:app`
