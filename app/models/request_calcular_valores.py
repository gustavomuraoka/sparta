from pydantic import BaseModel, Field, field_validator
from typing import List

class Cota(BaseModel):
    valor: float = Field(..., description="Valor da cota")
    quantidades: List[float] = Field(
        ..., 
        description="Lista de quantidade de cotas possuídas por cada cotista no determinado período",
    )

    @field_validator('valor')
    @classmethod
    def validar_valor(cls, v):
        if v <= 0:
            raise ValueError('Valor da cota deve ser positivo')
        return v
    
    @field_validator('quantidades')
    @classmethod
    def validar_quantidades(cls, v):
        if not v:
            raise ValueError('Lista de quantidades não pode estar vazia')
        return v

class RequestCalcularValores(BaseModel):
    taxa: float = Field(..., description="Taxa de Administração")
    cotas: List[Cota] = Field(..., description="Lista onde cada índice representa o estado da cota no determinado período")

    @field_validator('taxa')
    @classmethod
    def validar_taxa(cls, v):
        if v < 0:
            raise ValueError('A taxa deve ser positiva')
        return v