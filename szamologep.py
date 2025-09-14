operators = input("What operators do u wanna use?(+ - * /): ")
num1 = int(input("Give a number!: "))
num2 = int(input("Give a number!: "))

#+#
if operators == "+":
    total = num1 + num2
    print(f"The 2 number equal: {total}")
#-#
elif operators == "-":
    kivonas = num1 - num2
    print(f"The 2 number equal: {kivonas}")
#multiply#
elif operators == "*":
    szorzas = num1 * num2
    print(f"The 2 number equal: {szorzas}")
#divide#
elif operators == "/":
    osztas = num1 * num2
    print(f"The 2 number equal: {osztas}")
#if not using any of it#
else:
    print("Use +, -, *, / only!")

