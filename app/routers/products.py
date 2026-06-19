# Router de produtos — endpoints do CRUD de produtos

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from app.services import product_service
from app.utils.auth import obter_usuario_atual
from app.models.user import User

router = APIRouter(prefix="/products", tags=["Produtos"])


@router.post("/", response_model=ProductResponse, status_code=201)
def criar_produto(
    dados: ProductCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)  # rota protegida
):
    """Cria um novo produto. Requer autenticação."""
    return product_service.criar_produto(db, dados)


@router.get("/", response_model=list[ProductResponse])
def listar_produtos(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Lista todos os produtos cadastrados."""
    return product_service.listar_produtos(db)


@router.get("/{produto_id}", response_model=ProductResponse)
def buscar_produto(
    produto_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna os dados de um produto pelo ID."""
    return product_service.buscar_produto(db, produto_id)


@router.put("/{produto_id}", response_model=ProductResponse)
def atualizar_produto(
    produto_id: int,
    dados: ProductUpdate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Atualiza os dados de um produto."""
    return product_service.atualizar_produto(db, produto_id, dados)


@router.delete("/{produto_id}")
def deletar_produto(
    produto_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Remove um produto do sistema."""
    return product_service.deletar_produto(db, produto_id)
