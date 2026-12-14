horas = int(input("Horas: "))
mensalista = input("Mensalista (s/n): ").strip().lower()

if horas <= 0 or mensalista not in ("s", "n"):
    print("Informações inválidas.")

elif mensalista == "s":
    total = 0

    print(f"Total a pagar: R$ {total:.2f}")

else:
    total = horas * 6.00

    # Verifique se o valor ultrapassou o limite.
    if total > 30.00:
        total = 30.00

    print(f"Total a pagar: R$ {total:.2f}")