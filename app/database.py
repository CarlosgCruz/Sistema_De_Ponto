from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

# URL de conexão com o banco de dados SQLite (ponto.db na raiz do projeto)
SQLALCHEMY_DATABASE_URL = "sqlite:///./ponto.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Cada instância do SessionLocal será uma sessão de conversa com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Função para obter a sessão do banco em cada requisição da API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()