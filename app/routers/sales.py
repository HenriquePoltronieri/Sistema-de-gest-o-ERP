# Router de vendas — endpoints de criação e consulta de vendas

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.sale import SaleCreate, SaleResponse
from app.services import sale_service
from app.utils.auth import obter_usuario_atual
from app.models.user import User

router = APIRouter(prefix="/sales", tags=["Vendas"])


@router.post("/", response_model=SaleResponse, status_code=201)
def criar_venda(
    dados: SaleCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """
    Registra uma nova venda.
    Verifica estoque, desconta automaticamente e calcula o valor total.
    """
    return sale_service.criar_venda(db, dados)


@router.get("/", response_model=list[SaleResponse])
def listar_vendas(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Lista todas as vendas com seus itens."""
    return sale_service.listar_vendas(db)


@router.get("/{venda_id}", response_model=SaleResponse)
def buscar_venda(
    venda_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna os dados de uma venda pelo ID."""
    return sale_service.buscar_venda(db, venda_id)
