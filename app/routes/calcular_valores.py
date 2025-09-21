from app.models.request_calcular_valores import RequestCalcularValores
from app.services.calcular_valores_service import CalcularValoresService
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()
service_calcular_valores = CalcularValoresService()

@router.post("/calcular-valores", response_model=List[float])
async def calcular_valores(request: RequestCalcularValores):
    try:
        resultados = service_calcular_valores.calcular_valores(request)
        return resultados
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno no cálculo")
