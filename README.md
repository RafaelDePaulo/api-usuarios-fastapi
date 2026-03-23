# API de Usuários com FastAPI

API desenvolvida em Python utilizando FastAPI para gerenciamento de usuários, com operações completas de CRUD.

## Funcionalidades

- Criar usuário
- Listar usuários
- Atualizar usuário por ID
- Deletar usuário por ID
- Validação de email duplicado

## Tecnologias

- Python
- FastAPI
- Pydantic
- Uvicorn

## Como executar o projeto

1. Instale as dependências:
python -m pip install fastapi uvicorn

2. Execute a aplicação:
python -m uvicorn main:app --reload

3. Acesse a documentação automática no navegador:
http://127.0.0.1:8000/docs

## Estrutura do projeto

API Usuarios/
├── main.py
├── README.md
└── .gitignore

## Observações

- Os dados são armazenados em memória
- Ao reiniciar a aplicação, os dados são perdidos
- Projeto desenvolvido para fins de estudo e prática com FastAPI

## Autor

Desenvolvido por Rafael de Paulo