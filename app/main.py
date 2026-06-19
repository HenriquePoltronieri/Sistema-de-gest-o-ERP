# Arquivo principal da aplicação — ponto de entrada do FastAPI

from fastapi import FastAPI
from app.database import engine, Base

# Importa todos os models para que o SQLAlchemy saiba que eles existem
# antes de criar as tabelas
from app.models import user, product, customer, sale

# Importa os routers com os endpoints de cada módulo
from app.routers import auth, products, customers, sales, dashboard

# Cria as tabelas no banco de dados se elas ainda não existirem
Base.metadata.create_all(bind=engine)

# Inicializa a aplicação FastAPI com nome e descrição
app = FastAPI(
    title="ERP Restaurante",
    description="Sistema simples de gestão para pequenos restaurantes e lanchonetes",
    version="1.0.0"
)

# Registra todos os routers na aplicação
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(customers.router)
app.include_router(sales.router)
app.include_router(dashboard.router)


# Rota raiz apenas para confirmar que a API está rodando
@app.get("/")
def inicio():
    return {"mensagem": "API do ERP Restaurante está funcionando!"}
