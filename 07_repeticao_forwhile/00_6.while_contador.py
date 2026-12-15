tentativas = 0

while tentativas < 3:
    senha = input(f"{tentativas + 1}. Senha: ")
    tentativas += 1
    print(f"Tentativas: {tentativas}")

else:
    print("Tentativas excedidas.")