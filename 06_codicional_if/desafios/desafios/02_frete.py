total = float(input("Compra: "))
uf = input("UF: ").strip().upper()

if total < 0:
    print(f"Valor não válido: ")
else:
    if total >=300 and uf == "CE":
        frete = 0
    else:
        frete = 25

print(f"Frete: R$ {frete:.2f}")
print(f"Total da compra: R$ {total + frete:.2f}")