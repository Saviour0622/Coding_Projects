import random
numb2= random.randint(1,10)
cont2= 0
print(numb2)
for i in range(6):
    cont2= cont2+1
    if cont2 == 6:
        print("perdiste")
        break
    guess2= int(input("adivina un numero entre 1 y 10: "))
    if guess2 == numb2:
        print("ganaste")
        break
    elif guess2 != numb2:
        loser = str(input("quieres intentar de nuevo?: "))
        if loser == "si":
            print("intenta de nuevo")
        elif loser == "no":
            print("perdiste")
            break
