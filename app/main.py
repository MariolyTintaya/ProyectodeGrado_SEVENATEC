from fastapi import FastAPI

app = FastAPI(
    title="SevenAtec System",
    description="Sistema web de asistencia comercial inteligente",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"mensaje": "Sistema SevenAtec funcionando ✅"}