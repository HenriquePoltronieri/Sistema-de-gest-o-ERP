# Router de clientes — endpoints do CRUD de clientes

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse
from app.services import customer_service
from app.utils.auth import obter_usuario_atual
from app.models.user import User

router = APIRouter(prefix="/customers", tags=["Clientes"])


@router.post("/", response_model=CustomerResponse, status_code=201)
def criar_cliente(
    dados: CustomerCreate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Cadastra um novo cliente."""
    return customer_service.criar_cliente(db, dados)


@router.get("/", response_model=list[CustomerResponse])
def listar_clientes(
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Lista todos os clientes cadastrados."""
    return customer_service.listar_clientes(db)


@router.get("/{cliente_id}", response_model=CustomerResponse)
def buscar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Retorna os dados de um cliente pelo ID."""
    return customer_service.buscar_cliente(db, cliente_id)


@router.put("/{cliente_id}", response_model=CustomerResponse)
def atualizar_cliente(
    cliente_id: int,
    dados: CustomerUpdate,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Atualiza os dados de um cliente."""
    return customer_service.atualizar_cliente(db, cliente_id, dados)


@router.delete("/{cliente_id}")
def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db),
    usuario_atual: User = Depends(obter_usuario_atual)
):
    """Remove um cliente do sistema."""
    return customer_service.deletar_cliente(db, cliente_id)
