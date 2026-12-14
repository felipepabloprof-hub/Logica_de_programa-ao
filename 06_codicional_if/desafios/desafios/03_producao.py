meta = int(input("Meta: "))
producao = int(input("Produção: "))

if meta <= 0 or producao < 0:
    print("Valores inválidos!")
else:
    percentual = (producao / meta) * 100

    if percentual < 100:
        classificacao = "Abaixo da meta"
    elif percentual == 100:
        classificacao = "Meta atingida"
    else:
        classificacao = "Acima da meta"

    print("\n--- INDICADORES DE PRODUÇÃO ---")
    print(f"Meta: {meta}")
    print(f"Produção: {producao}")
    print(f"Percentual de atingimento: {percentual:.2f}%")
    print(f"Classificação: {classificacao}")