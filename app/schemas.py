from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# O que receber para criar um colaborador
class ColaboradorCreate(BaseModel):
    nome: str
    codigo_acesso: str
    cargo: Optional[str] = None

# O que o sistema recebe quando alguém digita o código na recepção
class RegistroPontoCreate(BaseModel):
    codigo_acesso: str
    tipo_ponto: str

# Como o sistema responde (mostra os dados)
class RegistroPontoResponse(BaseModel):
    id: int
    data_hora: datetime
    tipo_ponto: str
    
    class Config:
        from_attributes = True

# Resposta para consultar status do colaborador
class ColaboradorStatus(BaseModel):
    id: int
    nome: str
    codigo_acesso: str
    cargo: Optional[str] = None
    ativo: bool
    bateu_ponto_hoje: bool
    ultimo_tipo_ponto: Optional[str] = None
    
    class Config:
        from_attributes = True