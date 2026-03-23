from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Estado da aplicação
usuarios = []
proximo_id = 1

# Modelos
class Usuario(BaseModel):
    nome: str
    email: str


class UsuarioUpdate(BaseModel):
    nome: str
    email: str


# Rotas
@app.get("/")
def read_root():
    return {"status": "ok", "api": "usuarios"}


@app.get("/usuarios")
def listar_usuarios():
    return usuarios


@app.post("/usuarios")
def criar_usuario(usuario: Usuario):
    global proximo_id

    for usuario_existente in usuarios:
        if usuario_existente["email"] == usuario.email:
            raise HTTPException(status_code=400, detail="Email já cadastrado")

    novo_usuario = {
        "id": proximo_id,
        "nome": usuario.nome,
        "email": usuario.email
    }

    usuarios.append(novo_usuario)
    proximo_id += 1

    return {
        "mensagem": "Usuário criado com sucesso",
        "usuario": novo_usuario
    }


@app.put("/usuarios/{usuario_id}")
def atualizar_usuario(usuario_id: int, usuario_atualizado: UsuarioUpdate):
    for usuario_existente in usuarios:
        if usuario_existente["id"] == usuario_id:
            for outro_usuario in usuarios:
                if (
                    outro_usuario["email"] == usuario_atualizado.email
                    and outro_usuario["id"] != usuario_id
                ):
                    raise HTTPException(status_code=400, detail="Email já cadastrado")

            usuario_existente["nome"] = usuario_atualizado.nome
            usuario_existente["email"] = usuario_atualizado.email

            return {
                "mensagem": "Usuário atualizado com sucesso",
                "usuario": usuario_existente
            }

    raise HTTPException(status_code=404, detail="Usuário não encontrado")


@app.delete("/usuarios/{usuario_id}")
def deletar_usuario(usuario_id: int):
    for usuario_existente in usuarios:
        if usuario_existente["id"] == usuario_id:
            usuarios.remove(usuario_existente)
            return {"mensagem": "Usuário deletado com sucesso"}

    raise HTTPException(status_code=404, detail="Usuário não encontrado")