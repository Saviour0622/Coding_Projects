# Escribe tu código aquí :-)
peso= int(input("ingrese su peso: "))
altura= int(input("ingrese su altura: "))
bmi= (peso/altura**2)

if bmi < 18.5:
    print(bmi, "es de bajo peso.")
elif bmi >= 18.5 and bmi < 24.9:
    print(bmi, "es normal.")
elif bmi > 25 and bmi < 29.9:
    print(bmi, "es de sobrepeso")
elif bmi >= 30:
    print(bmi, "es de obesidad.")
