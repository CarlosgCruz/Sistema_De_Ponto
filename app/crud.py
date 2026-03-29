from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime
from sqlalchemy import func 

def get_colaborador_by_codigo(db: Session, codigo: str):
    """Busca um funcionário pelo código que ele digita na recepção"""
    return db.query(models.Colaborador).filter(models.Colaborador.codigo_acesso == codigo).first()

def get_colaborador_by_id(db: Session, colaborador_id: int):
    """Busca um colaborador pelo ID"""
    return db.query(models.Colaborador).filter(models.Colaborador.id == colaborador_id).first()

def criar_colaborador(db: Session, colaborador: schemas.ColaboradorCreate):
    """Cadastra um novo funcionário no sistema"""
    db_colaborador = models.Colaborador(
        nome=colaborador.nome,
        codigo_acesso=colaborador.codigo_acesso,
        cargo=colaborador.cargo
    )
    db.add(db_colaborador)
    db.commit()
    db.refresh(db_colaborador)
    return db_colaborador

def deletar_colaborador(db: Session, colaborador_id: int):
    """Remove um colaborador do sistema (delete físico)"""
    db_colaborador = db.query(models.Colaborador).filter(models.Colaborador.id == colaborador_id).first()
    if db_colaborador:
        db.delete(db_colaborador)
        db.commit()
        return True
    return False

def get_colaborador_com_status(db: Session, codigo: str):
    """Busca colaborador por código e retorna status do ponto hoje"""
    colaborador = get_colaborador_by_codigo(db, codigo)
    if not colaborador:
        return None
    
    ultima_batida = obter_ultima_batida_hoje(db, colaborador.id)
    bateu_ponto_hoje = ultima_batida is not None
    ultimo_tipo_ponto = ultima_batida.tipo_ponto if ultima_batida else None
    
    return {
        "id": colaborador.id,
        "nome": colaborador.nome,
        "codigo_acesso": colaborador.codigo_acesso,
        "cargo": colaborador.cargo,
        "ativo": colaborador.ativo,
        "bateu_ponto_hoje": bateu_ponto_hoje,
        "ultimo_tipo_ponto": ultimo_tipo_ponto
    }

def obter_ultima_batida_hoje(db: Session, colaborador_id: int):
    """Verifica qual foi o último registro do funcionário no dia atual"""
    hoje = datetime.now().date()
    return db.query(models.RegistroPonto).filter(
        models.RegistroPonto.colaborador_id == colaborador_id,
        func.date(models.RegistroPonto.data_hora) == hoje
    ).order_by(models.RegistroPonto.data_hora.desc()).first()

def registrar_ponto_inteligente(db: Session, colaborador_id: int):
    """Define o tipo de ponto automaticamente com base no histórico do dia"""
    ultima_batida = obter_ultima_batida_hoje(db, colaborador_id)
    
    if not ultima_batida:
        tipo_automatico = "ENTRADA"
    elif ultima_batida.tipo_ponto == "ENTRADA":
        tipo_automatico = "SAIDA_ALMOCO"
    elif ultima_batida.tipo_ponto == "SAIDA_ALMOCO":
        tipo_automatico = "RETORNO_ALMOCO"
    elif ultima_batida.tipo_ponto == "RETORNO_ALMOCO":
        tipo_automatico = "SAIDA_FINAL"
    else:
        # Se ele já bateu as 4 vezes, registrar como hora extra ou saída extra
        tipo_automatico = "SAIDA_EXTRA"

    db_ponto = models.RegistroPonto(
        colaborador_id=colaborador_id,
        tipo_ponto=tipo_automatico,
        data_hora=datetime.now()
    )
    db.add(db_ponto)
    db.commit()
    db.refresh(db_ponto)
    return db_ponto

def listar_pontos_colaborador(db: Session, colaborador_id: int):
    """Busca todo o histórico de um funcionário específico"""
    return db.query(models.RegistroPonto).filter(models.RegistroPonto.colaborador_id == colaborador_id).all()