# Serviço de clientes — lógica do CRUD de clientes

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate, CustomerUpdate


def criar_cliente(db: Session, dados: CustomerCreate) -> Customer:
    """Cria um novo cliente no banco de dados."""
    novo_cliente = Customer(
        nome=dados.nome,
        telefone=dados.telefone,
        email=dados.email
    )
    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)
    return novo_cliente


def listar_clientes(db: Session) -> list[Customer]:
    """Retorna todos os clientes cadastrados."""
    return db.query(Customer).all()


def buscar_cliente(db: Session, cliente_id: int) -> Customer:
    """Retorna um cliente pelo ID ou lança erro 404 se não encontrar."""
    cliente = db.query(Customer).filter(Customer.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cliente não encontrado")
    return cliente


def atualizar_cliente(db: Session, cliente_id: int, dados: CustomerUpdate) -> Customer:
    """Atualiza os campos informados de um cliente."""
    cliente = buscar_cliente(db, cliente_id)

    campos_atualizados = dados.model_dump(exclude_unset=True)
    for campo, valor in campos_atualizados.items():
        setattr(cliente, campo, valor)

    db.commit()
    db.refresh(cliente)
    return cliente


def deletar_cliente(db: Session, cliente_id: int) -> dict:
    """Remove um cliente do banco de dados."""
    cliente = buscar_cliente(db, cliente_id)
    db.delete(cliente)
    db.commit()
    return {"mensagem": "Cliente deletado com sucesso"}
