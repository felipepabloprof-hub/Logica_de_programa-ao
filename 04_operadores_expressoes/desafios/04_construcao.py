RESERVA = 10
largura = float(input("Largura: "))
comprimento = float(input("Comprimento: "))
preco_m2 = float(input("Preço por metro²: "))

area_sala = largura * comprimento
area_adicional = area_sala * RESERVA / 100
area_total = area_sala + area_adicional
custo_total = area_total + preco_m2

print(f"Área da sala: {area_sala:.2f}")
print(f"Área total com reserva: {area_adicional:.2f}")
print(f"Área total de material: {area_total:.2f}")
print(f"Custo total fa construção: R$ {custo_total:.2f}")
