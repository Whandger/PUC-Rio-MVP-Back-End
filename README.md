# ⚙️ EasyGym - Backend

API responsável pelo gerenciamento de treinos do sistema **EasyGym**.

Este backend fornece endpoints para criação, leitura, atualização e exclusão de treinos e exercícios, além de documentação interativa com Swagger.

---

## 📌 Sobre o projeto

O backend do **EasyGym** foi desenvolvido utilizando **Flask** e **SQLite**, com foco em simplicidade e organização.

Ele permite:

* Criar treinos com múltiplos exercícios
* Listar treinos e seus exercícios
* Atualizar exercícios
* Deletar treinos completos

---

## 🚀 Tecnologias utilizadas

* Python 🐍
* Flask
* SQLAlchemy
* SQLite
* Flasgger (Swagger UI)
* Flask-CORS

---

## 📂 Estrutura do projeto

```
backend/
│
├── run.py
├── .env
├── server/
│   ├── app.py
│   ├── config/
│   │   └── config.py
│   ├── routes/
│   │   └── dataroute.py
│   └── __init__.py
```

---

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/easygym-backend.git
cd easygym-backend
```

---

### 2. Crie e ative um ambiente virtual

```bash
python -m venv venv
```

#### Linux / Mac:

```bash
source venv/bin/activate
```

#### Windows:

```bash
venv\Scripts\activate
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```
---

### 4. Configure o `.env`

```
FLASK_ENV=development
SECRET_KEY=uma_chave_secreta_para_dev
APP_PORT=5000
DATABASE_URL=sqlite:///easyGym.db
```

---

### 5. Execute o servidor

```bash
python run.py
```

Servidor disponível em:

```
http://127.0.0.1:5000
```

---

## 📚 Documentação da API (Swagger)

Acesse:

```
http://127.0.0.1:5000/docs/
```

---

### Ambiente virtual (venv)

O projeto utiliza um **ambiente virtual Python** para isolar dependências.  

Para criar e ativar o ambiente:

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / Mac
source venv/bin/activate
```
## 📂 Arquivos ignorados pelo Git

O repositório ignora automaticamente:
```
- `.env` – variáveis de ambiente
- `venv/` – ambiente virtual
- `__pycache__/` – arquivos compilados do Python
- `database.db` – banco de dados SQLite local
```

## 🔗 Endpoints principais

### 📥 Criar treino

`POST /data/salvar_treinos`

### 📤 Listar treinos

`GET /data/ler_treinos`

### ✏️ Atualizar exercício

`PUT /data/atualizar_treino/{idExercicio}`

### ❌ Deletar treino

`DELETE /data/deletar_treino/{id}`

---

## 🗄️ Estrutura do banco de dados

### Tabela: `Treino`

| Campo       | Tipo    |
| ----------- | ------- |
| id          | INTEGER |
| nome_treino | TEXT    |

### Tabela: `Exercicios`

| Campo          | Tipo    |
| -------------- | ------- |
| id             | INTEGER |
| id_treino      | INTEGER |
| nome_exercicio | TEXT    |
| series         | INTEGER |
| repeticao      | INTEGER |

---

## 🔄 Integração com o Frontend

O frontend consome a API via:

```
http://127.0.0.1:5000/data
```

Certifique-se de que o backend esteja rodando antes de iniciar o frontend.

---

## 🧠 Funcionalidades técnicas

* Arquitetura com **Blueprints**
* Uso de **SQLAlchemy com SQL bruto**
* Criação automática de tabelas
* Suporte a CORS
* Documentação automática com Swagger
* Uso de variáveis de ambiente (.env)

---

## ⚠️ Observações

* O banco de dados é criado automaticamente ao iniciar a aplicação
* O modo de execução depende da variável `FLASK_ENV`
* Foreign Keys no SQLite estão ativadas via PRAGMA

---

## 📄 Licença

Este projeto está sob a licença MIT.
