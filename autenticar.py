usuarios = {
    "admin": "1234",
    "joao": "senha123",
    "maria": "abc@2024"
}

def autenticar(usuario, senha):
    if usuarios.get(usuario) == senha:
        return True
    else:
        return False