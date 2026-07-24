from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, productos,ocr 

app = FastAPI(
    title="SevenAtec API",
    description="Sistema web de asistencia comercial inteligente",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(productos.router)
app.include_router(ocr.router)
@app.get("/")
def root():
    return {
        "sistema": "SevenAtec API",
        "version": "1.0.0",
        "estado": "activo"
    }