# K-ACCES

API FastAPI pour le projet K-ACCES.

## Demarrage

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

L'API sera disponible sur `http://127.0.0.1:8000` et sa documentation interactive sur `http://127.0.0.1:8000/docs`.

## Tests

```bash
pytest
```
