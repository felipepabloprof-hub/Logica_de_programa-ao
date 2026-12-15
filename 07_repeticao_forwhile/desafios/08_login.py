tentativas = 0

while tentativas < 3:
    usuario = input("Digite o usuário: ")
    senha = input("Digite a senha: ")

    tentativas += 1

    if usuario == "admin" and senha == "1234":
        print("Acesso autorizado! Bem-vindo, admin.")
        break
    else:
        print("Usuário ou senha incorretos!")

if tentativas == 3 and (usuario != "admin" or senha != "1234"):
    print("Número máximo de tentativas atingido. Acesso bloqueado.")

print(f"Total de tentativas utilizadas: {tentativas}")