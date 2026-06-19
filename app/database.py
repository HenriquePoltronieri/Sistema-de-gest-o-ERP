# Configuração da conexão com o banco de dados MySQL usando SQLAlchemy

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()  # carrega as variáveis do arquivo .env

DATABASE_URL = os.getenv("DATABASE_URL")

# O engine é responsável por gerenciar a conexão com o banco
engine = create_engine(DATABASE_URL)

# SessionLocal é a fábrica de sessões — cada requisição vai usar uma sessão diferente
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base é a classe pai que todos os models vão herdar
Base = declarative_base()


# Função que cria e fecha a sessão do banco automaticamente
# É usada como dependência nas rotas do FastAPI (Depends)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
