linhas ="="*50
while True:
    print("dentro do laço")
    opcao = int(input("Digite um código(1,2,3,0):"))

    if opcao == 1:
        print(f"Você digitou a opção: {opcao}")
    elif opcao == 2:
         print(f"Você digitou a opção: {opcao}")
    elif opcao == 3:
         print(f"Você digitou a opção: {opcao}")
    elif opcao == 0:
         sair = input("Deseja realmente sair(s/n)? ")
         if(sair == "s"):
            print(f"Você digitou a opção: {opcao}")
            print(f"{opcao} sistema interrompido!")
            break
   
    else:
         print(f"Você digitou a opção: {opcao}")
         print(f"Opção: {opcao} inválida")

    print("dentro do laço")   