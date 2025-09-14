operators = input("What operators do u wanna use?(+ - * /): ")
szam1 = int(input("Adj meg egy számot!: "))
szam2 = int(input("Adj meg egy számot!: "))

#össze adás#
if operators == "+":
    total = szam1 + szam2
    print(f"A 2 szám összege: {total}")
#kivonas#
elif operators == "-":
    kivonas = szam1 - szam2
    print(f"A 2 szám különbsége: {kivonas}")
#szorzas#
elif operators == "*":
    szorzas = szam1 * szam2
    print(f"A 2 szám szorzata: {szorzas}")
#osztas#
elif operators == "/":
    osztas = szam1 * szam2
    print(f"A 2 szám osztása: {osztas}")
#ha nem ezt hasznaljak#
else:
    print("Use +, -, *, / only!")
