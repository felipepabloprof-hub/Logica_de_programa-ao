numero = int(input("Número: "))

if numero <= 0:
    print("Erro: digite um número inteiro positivo.")
else:
    
    for i in range(1, 6):

        multiplo = numero * i
        print(multiplo)