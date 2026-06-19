# Schemas de venda — validam os dados que entram e saem da API

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# Dados de cada item da venda (recebidos na requisição)
class SaleItemCreate(BaseModel):
    product_id: int
    quantidade: int


# Dados para criar uma nova venda
class SaleCreate(BaseModel):
    customer_id: Optional[int] = None  # cliente é opcional (venda sem cadastro)
    itens: List[SaleItemCreate]


# Dados de um item retornado pela API
class SaleItemResponse(BaseModel):
    id: int
    product_id: int
    quantidade: int
    preco_unitario: float

    class Config:
        from_attributes = True


# Dados de uma venda retornada pela API
class SaleResponse(BaseModel):
    id: int
    customer_id: Optional[int]
    valor_total: float
    data_venda: datetime
    itens: List[SaleItemResponse]

    class Config:
        from_attributes = True
