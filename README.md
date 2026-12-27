# 🚀 FastAPI Studies

Repositório dedicado aos meus estudos práticos e evolução no desenvolvimento de APIs de alta performance com **FastAPI** e **Python**. 

A trilha de aprendizado deste repositório é estruturada e inspirada nos capítulos do livro ***Mastering FastAPI with Python***, de **Ayman Alheraki**, evoluindo desde a criação de rotas básicas até arquitetura de microsserviços e deploy em produção.

---

## 📚 Trilha de Aprendizado (Baseada no Livro)

Cada pasta ou módulo deste repositório acompanha os conceitos fundamentais abordados ao longo dos capítulos da obra:

- [x] **Capítulo 1: Getting Started with FastAPI**
  - Configuração de ambiente virtual (`venv`), instalação do FastAPI e servidor ASGI (`Uvicorn`).
  - Criação dos primeiros endpoints (`GET`, `POST`, `PUT`, `DELETE`).
  - Exploração e customização da documentação interativa automática (**Swagger UI** e **ReDoc**).

- [x] **Capítulo 2: Data Validation with Pydantic**
  - Criação de schemas e modelos de dados com **Pydantic**.
  - Validação automática de tipos, parâmetros de rota (*Path*), parâmetros de consulta (*Query*) e corpo de requisição (*Request Body*).
  - Serialização de respostas e tratamento de erros de validação.

- [x] **Capítulo 3: Improving Performance with Async**
  - Programação assíncrona em Python (`async` / `await`) aplicada ao ecossistema ASGI (Starlette).
  - Gerenciamento de operações concorrentes e chamadas externas não-bloqueantes.

- [x] **Capítulo 4: Working with Databases**
  - Integração com bancos de dados relacionais (SQLite / PostgreSQL).
  - Mapeamento Objeto-Relacional (ORM) com **SQLAlchemy** e gerenciamento de sessões via Injeção de Dependências (`Depends`).
  - Operações CRUD completas, paginação e relacionamentos entre tabelas.

- [ ] **Capítulo 5: Best Practices for API Design & Security**
  - Estruturação modular de projetos utilizando `APIRouter`.
  - Autenticação e autorização com **OAuth2** e tokens **JWT**.
  - Criptografia de senhas, proteção de rotas e tratamento customizado de exceções HTTP.

- [ ] **Capítulo 6: Building Microservices with FastAPI**
  - Comunicação entre serviços independentes e design orientado a microsserviços.
  - Tarefas em segundo plano (*Background Tasks*) e mensageria.

- [ ] **Capítulo 7: Deploying FastAPI in Production**
  - Testes automatizados com **Pytest** e `TestClient`.
  - Containerização da aplicação com **Docker** e `docker-compose`.
  - Boas práticas de variáveis de ambiente, logs e servidores de produção.

---

## ⚙️ Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd FastAPI-Studies
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv venv
   # Linux/macOS
   source venv/bin/activate
   # Windows
   venv\Scripts\activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt"
   ```

4. **Inicie o servidor de desenvolvimento (dentro da pasta do projeto desejado):**
   ```bash
   fastapi dev main.py
   ```
   Acesse a documentação interativa em: `http://127.0.0`
