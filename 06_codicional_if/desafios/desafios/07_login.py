usuario = input("Usuário: ").strip().lower()
senha = input("Senha fictícia: ")

if usuario == "admin" and senha == "1234":
    print("Acesso administrativo")

elif usuario == "aluno" and senha == "5678":
    print("Acesso restrito")

else:
    print("Acesso negado")