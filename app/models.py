from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Colaborador(Base):
    __tablename__ = "colaboradores"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    codigo_acesso = Column(String, unique=True, index=True, nullable=False)
    cargo = Column(String)
    ativo = Column(Boolean, default=True)

    pontos = relationship("RegistroPonto", back_populates="colaborador")

class RegistroPonto(Base):
    __tablename__ = "registros_ponto"

    id = Column(Integer, primary_key=True, index=True)
    data_hora = Column(DateTime, default=datetime.now)
    tipo_ponto = Column(String)
    colaborador_id = Column(Integer, ForeignKey("colaboradores.id"))

    colaborador = relationship("Colaborador", back_populates="pontos")