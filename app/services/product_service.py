# Serviço de produtos — lógica do CRUD de produtos

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate


def criar_produto(db: Session, dados: ProductCreate) -> Product:
    """Cria um novo produto no banco de dados."""
    novo_produto = Product(
        nome=dados.nome,
        descricao=dados.descricao,
        preco=dados.preco,
        quantidade_estoque=dados.quantidade_estoque,
        categoria=dados.categoria
    )
    db.add(novo_produto)
    db.commit()
    db.refresh(novo_produto)
    return novo_produto


def listar_produtos(db: Session) -> list[Product]:
    """Retorna todos os produtos cadastrados."""
    return db.query(Product).all()


def buscar_produto(db: Session, produto_id: int) -> Product:
    """Retorna um produto pelo ID ou lança erro 404 se não encontrar."""
    produto = db.query(Product).filter(Product.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")
    return produto


def atualizar_produto(db: Session, produto_id: int, dados: ProductUpdate) -> Product:
    """Atualiza os campos informados de um produto."""
    produto = buscar_produto(db, produto_id)

    # Percorre apenas os campos que foram enviados na requisição
    campos_atualizados = dados.model_dump(exclude_unset=True)
    for campo, valor in campos_atualizados.items():
        setattr(produto, campo, valor)

    db.commit()
    db.refresh(produto)
    return produto


def deletar_produto(db: Session, produto_id: int) -> dict:
    """Remove um produto do banco de dados."""
    produto = buscar_produto(db, produto_id)
    db.delete(produto)
    db.commit()
    return {"mensagem": "Produto deletado com sucesso"}
