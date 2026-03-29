# Sistema de Ponto Eletrônico

Este projeto foi desenvolvido com o objetivo de modernizar processos analógicos e manuais em empresas de logística e varejo.

## 🚀 Descrição

Este sistema permite:
- Cadastrar colaboradores (nome, código de acesso e cargo)
- Registrar ponto automático a partir do código de acesso
- Consultar se colaborador bateu ponto hoje e tipo da última batida
- Deletar colaborador (opção administrativa)
- Interface web para digitar código e registrar ponto

## Como o sistema funciona:
- Identificação Simplificada: O colaborador digita seu código no teclado numérico.
- Lógica Inteligente: O sistema consulta o banco de dados e identifica automaticamente o próximo passo (Entrada ➡️ Almoço ➡️ Retorno ➡️ Saída).
- Feedback em Tempo Real: Uma interface web clara confirma o registro com o nome do funcionário e o horário oficial do servidor.
- Segurança e Integridade: Os dados são armazenados em um banco de dados relacional robusto (PostgreSQL), garantindo que os registros sejam imutáveis e auditáveis.

## 🧱 Tecnologias

- Python 
- FastAPI
- SQLAlchemy
- SQLite (banco local `ponto.db`)
- Python-dotenv (`.env`)
- Uvicorn
- HTML/CSS/JavaScript

## 🛠️ Configuração e execução

1. Crie e ative um ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate # unix
.venv\Scripts\activate   # windows
```

2. Instale as dependências

```bash
pip install -r requirements.txt
```

3. Ajuste `.env` (opcional)

```ini
DATABASE_URL="sqlite:///./ponto.db"
```

4. Execute o servidor

```bash
uvicorn app.main:app --reload
```

5. Acesse a aplicação

- Frontend: `http://127.0.0.1:8000`

![alt text](image.png)

- API docs: `http://127.0.0.1:8000/docs`

![alt text](image-1.png)

## 🧩 Funcionalidades da API

- `POST /colaboradores/` - cadastrar colaborador
- `DELETE /colaboradores/{colaborador_id}` - excluir colaborador
- `GET /colaboradores/{codigo_acesso}` - consultar status de ponto
- `POST /bater-ponto-inteligente/` - registrar ponto automaticamente

## 🧼 Observações

- CORS está configurado com `allow_origins=["*"]` (uso local). Em produção, definir origens específicas.
- O endpoint de exclusão de colaborador faz remoção física. Para produção, pode-se criar soft-delete.
- A regra de ponto segue fluxo: ENTRADA -> SAIDA_ALMOCO -> RETORNO_ALMOCO -> SAIDA_FINAL -> SAIDA_EXTRA.
