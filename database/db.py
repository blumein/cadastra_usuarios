import json

Arquivo = "usuarios.json"


def carregar_usuarios():
    try:
        with open(Arquivo, "r") as arquivo:
            return json.load(arquivo)
    except:
        return []


def salvar_usuarios(usuarios):
    try:
        with open(Arquivo, "w") as arquivo:
            json.dump(usuarios, arquivo, indent=4)
    except:
        return 404
