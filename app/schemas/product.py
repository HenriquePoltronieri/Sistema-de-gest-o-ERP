# Schemas do produto — validam os dados que entram e saem da API

from pydantic import BaseModel
from typing import Optional


# Dados para criar um novo produto
class ProductCreate(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: float
    quantidade_estoque: int = 0
    categoria: Optional[str] = None


# Dados para atualizar um produto (todos opcionais)
class ProductUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    quantidade_estoque: Optional[int] = None
    categoria: Optional[str] = None


# Dados retornados pela API
class ProductResponse(BaseModel):
    id: int
    nome: str
    descricao: Optional[str]
    preco: float
    quantidade_estoque: int
    categoria: Optional[str]

    class Config:
        from_attributes = True
