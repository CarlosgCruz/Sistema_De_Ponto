from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sistema de Ponto")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/colaboradores/", response_model=schemas.ColaboradorCreate)
def cadastrar_colaborador(colaborador: schemas.ColaboradorCreate, db: Session = Depends(get_db)):
    # Verifica se o código já existe para não dar erro de duplicata
    db_user = crud.get_colaborador_by_codigo(db, codigo=colaborador.codigo_acesso)
    if db_user:
        raise HTTPException(status_code=400, detail="Este código de acesso já está em uso.")
    return crud.criar_colaborador(db=db, colaborador=colaborador)

@app.delete("/colaboradores/{colaborador_id}")
def deletar_colaborador(colaborador_id: int, db: Session = Depends(get_db)):
    # Verifica se o colaborador existe
    db_colaborador = crud.get_colaborador_by_id(db, colaborador_id)
    if not db_colaborador:
        raise HTTPException(status_code=404, detail="Colaborador não encontrado.")
    
    # Remove o colaborador
    sucesso = crud.deletar_colaborador(db, colaborador_id)
    if sucesso:
        return {"message": "Colaborador removido com sucesso."}
    else:
        raise HTTPException(status_code=500, detail="Erro ao remover colaborador.")

@app.get("/colaboradores/{codigo_acesso}", response_model=schemas.ColaboradorStatus)
def consultar_colaborador(codigo_acesso: str, db: Session = Depends(get_db)):
    colaborador_status = crud.get_colaborador_com_status(db, codigo_acesso)
    if not colaborador_status:
        raise HTTPException(status_code=404, detail="Colaborador não encontrado.")
    return colaborador_status

@app.post("/bater-ponto-inteligente/")
def bater_ponto(registro: schemas.RegistroPontoCreate, db: Session = Depends(get_db)):
    # 1. Busca o funcionário
    funcionario = crud.get_colaborador_by_codigo(db, codigo=registro.codigo_acesso)
    if not funcionario:
        raise HTTPException(status_code=404, detail="Código de acesso inválido.")
    
    # 2. Registra o ponto com a lógica automática
    ponto = crud.registrar_ponto_inteligente(db=db, colaborador_id=funcionario.id)
    
    return {
        "funcionario": funcionario.nome,
        "tipo": ponto.tipo_ponto,
        "horario": ponto.data_hora.strftime("%H:%M:%S"),
        "msg": f"Ponto de {ponto.tipo_ponto} registrado!"
    }

app.mount("/", StaticFiles(directory="app/static", html=True), name="static")