from flask import Blueprint, request, jsonify
from backend.database import get_db
from backend.services import sale_service
from backend.utils.auth import jwt_required

sales_bp = Blueprint("sales", __name__, url_prefix="/api/sales")


def _item_dict(i):
    return {
        "id": i.id,
        "product_id": i.product_id,
        "quantidade": i.quantidade,
        "preco_unitario": i.preco_unitario
    }


def _venda_dict(v):
    return {
        "id": v.id,
        "customer_id": v.customer_id,
        "valor_total": v.valor_total,
        "data_venda": v.data_venda.isoformat() if v.data_venda else None,
        "itens": [_item_dict(i) for i in v.itens]
    }


@sales_bp.get("/")
@jwt_required
def listar():
    vendas = sale_service.listar_vendas(get_db())
    return jsonify([_venda_dict(v) for v in vendas])


@sales_bp.post("/")
@jwt_required
def criar():
    dados = request.get_json()
    if not dados or "itens" not in dados or not dados["itens"]:
        return jsonify({"erro": "Campo obrigatório: itens (lista não vazia)"}), 400
    venda = sale_service.criar_venda(get_db(), dados)
    return jsonify(_venda_dict(venda)), 201


@sales_bp.get("/<int:venda_id>")
@jwt_required
def buscar(venda_id):
    venda = sale_service.buscar_venda(get_db(), venda_id)
    return jsonify(_venda_dict(venda))
