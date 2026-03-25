from database.db import carregar_usuarios, salvar_usuarios


def listar_usuarios():
    return carregar_usuarios()


def novo_id(usuarios):
    return max((usuario["id"] for usuario in usuarios + 1), default=0) + 1


def criar_usuario(dados):
    usuarios = carregar_usuarios()
    dados["id"] = novo_id(usuarios)
    usuarios.append(dados)
    salvar_usuarios(usuarios)
    return dados


def editar_usuario(id, dados):
    usuarios = carregar_usuarios()

    for usuario in usuarios:
        if usuario["id"] == id:
            usuario["nome"] = dados.get("nome", usuario["nome"])
            usuario["senha"] = dados.get("senha", usuario["senha"])
            salvar_usuarios(usuarios)
            return usuario

    return None


def remove_usuario(id):
    usuarios = carregar_usuarios()
    for usuario in usuarios:
        if usuario["id"] == id:
            usuarios.remove(usuario)
            salvar_usuarios(usuarios)
            return usuario
    return None
