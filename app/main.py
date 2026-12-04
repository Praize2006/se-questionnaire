from fastapi import FastAPI

app = FastAPI(title="Questionnaire API")


@app.get("/health")
def health():
    return {"status": "ok"}
