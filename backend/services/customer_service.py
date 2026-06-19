from sqlalchemy.orm import Session
from backend.models.customer import Customer
from backend.utils.errors import AppError


def criar_cliente(db: Session, dados: dict) -> Customer:
    novo = Customer(
        nome=dados["nome"],
        telefone=dados.get("telefone"),
        email=dados.get("email")
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


def listar_clientes(db: Session) -> list:
    return db.query(Customer).all()


def buscar_cliente(db: Session, cliente_id: int) -> Customer:
    cliente = db.query(Customer).filter(Customer.id == cliente_id).first()
    if not cliente:
        raise AppError(404, "Cliente não encontrado")
    return cliente


def atualizar_cliente(db: Session, cliente_id: int, dados: dict) -> Customer:
    cliente = buscar_cliente(db, cliente_id)
    for campo, valor in dados.items():
        setattr(cliente, campo, valor)
    db.commit()
    db.refresh(cliente)
    return cliente


def deletar_cliente(db: Session, cliente_id: int) -> dict:
    cliente = buscar_cliente(db, cliente_id)
    db.delete(cliente)
    db.commit()
    return {"mensagem": "Cliente deletado com sucesso"}
