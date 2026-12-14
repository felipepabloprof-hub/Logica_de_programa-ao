largura = float(input("Largura: "))
comprimento = float(input("Comprimento: "))

if largura <= 0 or comprimento <= 0:
    print("Erro: as dimensões devem ser positivas.")

else:
    area = largura * comprimento

    if area <= 100:
        classificacao = "Pequeno"
    elif area <= 300:
        classificacao = "Médio"
    else:
        classificacao = "Grande"

    print(f"Área do terreno: {area:.2f} m²")
    print(f"Classificação: {classificacao}")