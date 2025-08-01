# Gestão de Estoque - API FastAPI

API para gerenciamento de estoque construída com FastAPI, SQLAlchemy e PostgreSQL.

---

## 🚀 Sobre o Projeto

Este projeto tem como objetivo oferecer uma API RESTful para cadastro, listagem, atualização e remoção de produtos em um sistema de gestão de estoque. 

Desenvolvido com foco em boas práticas, segurança (autenticação via JWT) e escalabilidade.

---

## 🛠 Tecnologias Utilizadas

- Python 3.10+
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic (validação de dados)
- python-dotenv (variáveis de ambiente)
- Uvicorn (servidor ASGI)
- pytest (testes)

---

## 📁 Estrutura do Projeto

Gestao_Estoque/
├── app/
│ ├── init.py
│ ├── main.py
│ ├── database.py
│ ├── models.py
│ ├── crud.py
│ ├── schemas.py
│ ├── auth.py
│ └── routes/
│ ├── init.py
│ ├── produtos.py
│ └── login.py
├── tests/
│ ├── init.py
│ └── test_produtos.py
├── .env
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore



---

## ⚙️ Configuração do Ambiente

1. Clone o repositório

```bash
git clone https://github.com/seuusuario/gestao_estoque.git
cd gestao_estoque
Crie e ative o ambiente virtual

python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
Instale as dependências

bash
Copiar
Editar
pip install -r requirements.txt
Configure o arquivo .env

Crie um arquivo .env na raiz do projeto e configure as variáveis:

env
DATABASE_URL=postgresql://postgres:3477@localhost:5432/gestao_estoque
SECRET_KEY=sua_chave_ultrasecreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
🚀 Como rodar o projeto
Execute o servidor local com hot reload:

uvicorn app.main:app --reload
Acesse a documentação interativa no navegador:


http://localhost:8000/docs

🧪 Testes
Para rodar os testes automatizados:



pytest
📄 Endpoints principais
Método	Endpoint	Descrição
POST	/login	Autenticação e obtenção token JWT
GET	/produtos	Lista todos os produtos
POST	/produtos	Cria um novo produto
PUT	/produtos/{id}	Atualiza um produto existente
DELETE	/produtos/{id}	Remove um produto

🤝 Contribuição
Pull requests são bem-vindos! Para mudanças maiores, abra uma issue primeiro para discutirmos.

📝 Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

📞 Contato
Sergio Silva – Juniosergio034@gmail.com