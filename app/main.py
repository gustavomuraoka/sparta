from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.calcular_valores import router as calcular_router

app = FastAPI(
    title="Sparta - Teste Técnico",
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(calcular_router, prefix="/api", tags=["Cálculo"])
