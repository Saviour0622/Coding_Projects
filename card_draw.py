
#ejercicio 5
#sabiduria de la frau: hacer que la J,Q,K y A sean 11,12,13 y 1 pero que el valor de todos sean 10 excepto el A.
#se usuaria probablemente una condicional para cuando sea 11,12,13,1
#para que enseñen j,k,Q o A pero que internamente sean los numeros.
import random
card= random.randint(1,13)
card2= random.randint(1,13)
if card == (11):
    print("la carta 1: J")
elif card == (12):
    print("la carta 1: Q")
elif card == (13):
    print("la carta 1: K")
elif card == (1):
    print("la carta 1: A")
else:
    print("la carta 1:",card)

if card2 == (11):
    print("la carta 2: J")
elif card2 == (12):
    print("la carta 2: Q")
elif card2 == (13):
    print("la carta 2: K")
elif card2 == (1):
    print("la carta 2: A")
else:
    print("la carta 2:",card2)

resul = (card+card2)
print("la suma es",resul)

card3= random.randint(1,13)
resul2= (card+card2+card3)
pregun = str(input("desea otra carta?: "))
if pregun == "si" :
    if card3 == (11):
        print("la carta 3: J")
    elif card3 == (12):
        print("la carta 3: Q")
    elif card3 == (13):
        print("la carta 3: K")
    elif card3 == (1):
        print("la carta 3: A")
    else:
        print("la carta 3:",card3)

    print("la suma seria:",resul2)
elif pregun == "no":
    print("a ok")



