from flask import Blueprint, request, jsonify
from backend.database import get_db
from backend.services import customer_service
from backend.utils.auth import jwt_required

customers_bp = Blueprint("customers", __name__, url_prefix="/api/customers")


def _cliente_dict(c):
    return {"id": c.id, "nome": c.nome, "telefone": c.telefone, "email": c.email}


@customers_bp.get("/")
@jwt_required
def listar():
    clientes = customer_service.listar_clientes(get_db())
    return jsonify([_cliente_dict(c) for c in clientes])


@customers_bp.post("/")
@jwt_required
def criar():
    dados = request.get_json()
    if not dados or "nome" not in dados:
        return jsonify({"erro": "Campo obrigatório: nome"}), 400
    cliente = customer_service.criar_cliente(get_db(), dados)
    return jsonify(_cliente_dict(cliente)), 201


@customers_bp.get("/<int:cliente_id>")
@jwt_required
def buscar(cliente_id):
    cliente = customer_service.buscar_cliente(get_db(), cliente_id)
    return jsonify(_cliente_dict(cliente))


@customers_bp.put("/<int:cliente_id>")
@jwt_required
def atualizar(cliente_id):
    dados = request.get_json() or {}
    cliente = customer_service.atualizar_cliente(get_db(), cliente_id, dados)
    return jsonify(_cliente_dict(cliente))


@customers_bp.delete("/<int:cliente_id>")
@jwt_required
def deletar(cliente_id):
    resultado = customer_service.deletar_cliente(get_db(), cliente_id)
    return jsonify(resultado)
