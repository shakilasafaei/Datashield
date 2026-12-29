from fastapi import FastAPI

app = FastAPI(
    title="DataShield - Classification Service",
    description="Analyse automatique de la sensibilité des données",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "application": "DataShield",
        "service": "Classification Service",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/levels")
def sensitivity_levels():
    return {
        "levels": [
            {"id": 1, "name": "Faible"},
            {"id": 2, "name": "Moyen"},
            {"id": 3, "name": "Important"},
            {"id": 4, "name": "Capital"}
        ]
    }