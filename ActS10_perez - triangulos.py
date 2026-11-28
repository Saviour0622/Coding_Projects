lado1 = int(input("ingrese un lado: "))
lado2 = int(input("ingrese otro lado: "))
lado3 = int(input("ingrese otro lado: "))


if lado1 == lado2 and lado2 == lado3 and lado1 == lado3:
    print("equilatero")
elif lado1 == lado2 or lado2 == lado3 or lado1 == lado3:
    print("ISÓSCELES")
elif lado1 != lado2 and lado2 != lado3 and lado1 != lado3:
    print("ESCALENO")

resul= (lado1+lado2+lado3)
print(resul)
