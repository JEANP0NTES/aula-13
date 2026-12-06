def autenticar(usuario: str, senha: str) -> bool:
    if not usuario or not senha:
        return False
    return True

if __name__ == "__main__":
    print(autenticar("admin", "1234"))
