import os
from flask import Flask, jsonify
from dotenv import load_dotenv
from backend.database import Base, engine, close_db
from backend.models import user, product, customer, sale
from backend.utils.errors import AppError

load_dotenv()


def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")

    Base.metadata.create_all(bind=engine)

    from backend.routes.auth import auth_bp
    from backend.routes.products import products_bp
    from backend.routes.customers import customers_bp
    from backend.routes.sales import sales_bp
    from backend.routes.dashboard import dashboard_bp
    from backend.routes.views import views_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(customers_bp)
    app.register_blueprint(sales_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(views_bp)

    app.teardown_appcontext(close_db)

    @app.errorhandler(AppError)
    def handle_app_error(e):
        return jsonify({"erro": e.mensagem}), e.status_code

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"erro": "Recurso não encontrado"}), 404

    @app.errorhandler(405)
    def method_not_allowed(e):
        return jsonify({"erro": "Método não permitido"}), 405

    return app
