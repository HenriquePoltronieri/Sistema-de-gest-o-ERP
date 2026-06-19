# Router do dashboard — endpoints de relatórios e resumo do negócio

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import dashboard_service
from app.utils.auth import obter_usuario_atual
from app.models.user import User

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/revenue")
def faturamento(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna o faturamento total e o número de vendas realizadas."""
    return dashboard_service.obter_faturamento(db)


@router.get("/low-stock")
def estoque_baixo(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna os produtos com estoque igual ou menor que 5 unidades."""
    return dashboard_service.obter_estoque_baixo(db)


@router.get("/top-products")
def produtos_mais_vendidos(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna os 5 produtos mais vendidos em quantidade."""
    return dashboard_service.obter_produtos_mais_vendidos(db)
