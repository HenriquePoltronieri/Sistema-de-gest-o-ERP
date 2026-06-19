from flask import Blueprint, jsonify
from backend.database import get_db
from backend.services import dashboard_service
from backend.utils.auth import jwt_required

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.get("/revenue")
@jwt_required
def faturamento():
    return jsonify(dashboard_service.obter_faturamento(get_db()))


@dashboard_bp.get("/low-stock")
@jwt_required
def estoque_baixo():
    return jsonify(dashboard_service.obter_estoque_baixo(get_db()))


@dashboard_bp.get("/top-products")
@jwt_required
def top_produtos():
    return jsonify(dashboard_service.obter_produtos_mais_vendidos(get_db()))
