# Escribe tu código aquí :-)
lado1 = int(input("ingrese un lado: "))
lado2 = int(input("ingrese otro lado: "))
lado3 = int(input("ingrese otro lado: "))

oper1= (lado1+lado2)
oper2= (lado2+lado3)
oper3= (lado3+lado1)

if oper1 < lado3 or oper2 < lado1 or oper3 < lado2:
    print("no")
else:
    print("si")
