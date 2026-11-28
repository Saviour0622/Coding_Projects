#import

from tkinter import *
import random
from tkinter import messagebox

#ventana principal
main= Tk()
main.title("Tic tac toe")
main.geometry("500x500")



#variables necesarias
XorO = random.randint(1,2)
X = Label(main, text = "X")
O = Label(main, text = "O")
inquiry = (XorO%2)
check1X= 0
check2X= 0
check3X= 0
check4X= 0
check5X= 0
check6X= 0
check7X= 0
check8X= 0
check9X= 0
check1O= 0
check2O= 0
check3O= 0
check4O= 0
check5O= 0
check6O= 0
check7O= 0
check8O= 0
check9O= 0
x1=Label(main, text = "X")
x2=Label(main, text = "X")
x3=Label(main, text = "X")
x4=Label(main, text = "X")
x5=Label(main, text = "X")
x6=Label(main, text = "X")
x7=Label(main, text = "X")
x8=Label(main, text = "X")
x9=Label(main, text = "X")

o1=Label(main, text = "O")
o2=Label(main, text = "O")
o3=Label(main, text = "O")
o4=Label(main, text = "O")
o5=Label(main, text = "O")
o6=Label(main, text = "O")
o7=Label(main, text = "O")
o8=Label(main, text = "O")
o9=Label(main, text = "O")
canva1= Label(main, width= 13, height= 6, bg= "green")
canva2= Label(main, width= 13, height= 6, bg= "green")
canva3= Label(main, width= 13, height= 6, bg= "green")


#marcador de victorias
Wins= Label(main, text= "wins")
winIndicator_O= Label(main, text= "O:")
winIndicator_X= Label(main, text= "X:")
Wins.place(x=15,y=10)
winIndicator_O.place(x=10,y=30)
winIndicator_X.place(x=11,y=50)
winsO=0
winsX=0
winsO_label = Label(main, text= str(winsO))
winsX_label = Label(main, text= str(winsX))
winsO_label.place(x= 30, y= 30)
winsX_label.place(x= 30, y= 50)

#indicador de turno
turnindic= Label(main, text= "es turno de:")
turnindic.place(x = 332, y = 39)
if inquiry == (0):
    X.place( x = 400, y = 40)
if inquiry != 0:
    O.place(x = 400, y = 40)

    #funcion para la logica de los turnos
def inquiry_followup():
    global inquiry
    inquiry = (XorO%2)
    if inquiry == 0:
        O.place_forget()
        X.place( x = 400, y = 40)
    elif inquiry != 0:
        X.place_forget()
        O.place(x = 400, y = 40)
 # funcion para quitar botones
def destroy(button):
    button.place_forget()

        #funciones para los botones de X o O

def Play1():
    global XorO
    global inquiry
    global check1X
    global check1O
    global x1
    global o1

    if inquiry == 0:
        check1X= 3

        x1.place(x = 115, y= 115)
    else:
        check1O= 3
        o1.place(x = 115, y= 115)
    XorO = XorO + 1
    inquiry = (XorO%2)

def Play2():
    global XorO
    global inquiry
    global check2X
    global check2O
    global x2
    global o2

    if inquiry == 0:
        check2X= 3
        x2.place(x = 225, y= 115)
    else:
        check2O= 3
        o2.place(x = 225, y= 115)
    XorO = XorO + 1
    inquiry = (XorO%2)

def Play3():
    global XorO
    global inquiry
    global check3X
    global check3O
    global x3
    global o3

    if inquiry == 0:
        check3X= 3
        x3.place(x = 345, y= 115)
    else:
        check3O= 3
        o3.place(x = 345, y= 115)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play4():
    global XorO
    global inquiry
    global check4X
    global check4O
    global x4
    global o4

    if inquiry == 0:
        check4X= 3
        x4.place(x = 115, y= 225)
    else:
        check4O= 3
        o4.place(x = 115, y= 225)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play5():
    global XorO
    global inquiry
    global check5X
    global check5O
    global x5
    global o5

    if inquiry == 0:
        check5X= 3
        x5.place(x = 225, y= 225)
    else:
        check5O= 3
        o5.place(x = 225, y= 225)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play6():
    global XorO
    global inquiry
    global check6X
    global check6O


    if inquiry == 0:
        check6X= 3
        x6.place(x = 345, y= 225)
    else:
        check6O= 3
        o6.place(x = 345, y= 225)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play7():
    global XorO
    global inquiry
    global check7X
    global check7O


    if inquiry == 0:
        check7X= 3
        x7.place(x = 115, y= 345)
    else:
        check7O= 3
        o7.place(x = 115, y= 345)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play8():
    global XorO
    global inquiry
    global check8X
    global check8O


    if inquiry == 0:
        check8X= 3
        x8.place(x = 225, y= 345)
    else:
        check8O= 3
        o8.place(x = 225, y= 345)
    XorO = XorO + 1
    inquiry = (XorO%2)
def Play9():
    global XorO
    global inquiry
    global check9X
    global check9O


    if inquiry == 0:
        check9X= 3
        x9.place(x = 345, y= 345)
    else:
        check9O= 3
        o9.place(x = 345, y= 345)
    XorO = XorO + 1
    inquiry = (XorO%2)

    #funcion para ver quien gano, y atualizar marcador de victoria
def winner():
    global winsO
    global winsX
    global winsX_label
    global winsO_label

    #X

    #vertical x check
    topFilaX= (check1X)+(check2X)+(check3X)
    middleFilaX=(check4X)+(check5X)+(check6X)
    bottomFilaX=(check7X)+(check8X)+(check9X)
    #horizontal x check
    leftColumnaX=(check1X)+(check4X)+(check7X)
    middleColumnaX=(check2X)+(check5X)+(check8X)
    rightColumnaX=(check3X)+(check6X)+(check9X)
    #diagonal x check
    leftDiagonalX=(check3X)+(check5X)+(check7X)
    rightDiagonalX=(check1X)+(check5X)+(check9X)

    #O

 #vertical O check
    topFilaO= (check1O)+(check2O)+(check3O)
    middleFilaO=(check4O)+(check5O)+(check6O)
    bottomFilaO=(check7O)+(check8O)+(check9O)
    #horizontal o check
    leftColumnaO=(check1O)+(check4O)+(check7O)
    middleColumnaO=(check2O)+(check5O)+(check8O)
    rightColumnaO=(check3O)+(check6O)+(check9O)
    #diagonal o check
    leftDiagonalO=(check3O)+(check5O)+(check7O)
    rightDiagonalO=(check1O)+(check5O)+(check9O)

    #aqui revisa si alguna de las filas, columnas, o diagonales suman a 9, ya que si suman a 9, significa que hay 3 en una raya
    if topFilaX == 9 or middleFilaX== 9 or bottomFilaX == 9 or leftColumnaX== 9 or middleColumnaX==9 or rightColumnaX==9 or leftDiagonalX==9 or rightDiagonalX==9:
        messagebox.showinfo("Ganador", "Jugador X ha ganado!")
        #aqui es donde se atualiza el marcador de victorias
        winsX_label.place_forget()
        winsX= winsX+1
        winsX_label= Label(main,text= str(winsX))
        winsX_label.place(x= 30, y= 50)
    elif topFilaO == 9 or middleFilaO== 9 or bottomFilaO == 9 or leftColumnaO== 9 or middleColumnaO==9 or rightColumnaO==9 or leftDiagonalO==9 or rightDiagonalO==9:
        messagebox.showinfo("Ganador", "Jugador O ha ganado!")
        winsO_label.place_forget()
        winsO= winsO+1
        winsO_label= Label(main,text= str(winsO))
        winsO_label.place(x= 30, y= 30)
    else:
        messagebox.showinfo("Ganador?", "Empate")


    #celdas ganadoras son las verdes
    if topFilaX == 9 or topFilaO == 9:
       canva1.place(x = 73, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 80)
       canva2.lower(belowThis= None)
       canva3.place(x= 313, y= 80)
       canva3.lower(belowThis=None)
    if middleFilaX == 9 or middleFilaO == 9:
       canva1.place(x = 73, y= 200)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 313, y= 200)
       canva3.lower(belowThis= None)
    if bottomFilaX == 9 or bottomFilaO == 9:
       canva1.place(x = 73, y= 320)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 320)
       canva2.lower(belowThis= None)
       canva3.place(x = 313, y= 320)
       canva3.lower(belowThis= None)
    if leftColumnaX == 9 or leftColumnaO == 9:
       canva1.place(x = 73, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 73, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 73, y= 320)
       canva3.lower(belowThis= None)
    if middleColumnaX == 9 or middleColumnaO == 9:
       canva1.place(x = 193, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 193, y= 320)
       canva3.lower(belowThis= None)
    if rightColumnaX == 9 or rightColumnaO == 9:
       canva1.place(x = 313, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 313, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 313, y= 320)
       canva3.lower(belowThis= None)
    if leftDiagonalX == 9 or leftDiagonalO == 9:
       canva1.place(x= 313, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 73, y= 320)
       canva3.lower(belowThis= None)
    if rightDiagonalX == 9 or rightDiagonalO == 9:
       canva1.place(x = 73, y= 80)
       canva1.lower(belowThis= None)
       canva2.place(x = 193, y= 200)
       canva2.lower(belowThis= None)
       canva3.place(x = 313, y= 320)
       canva3.lower(belowThis= None)






    #funcion para reiniciar el juego, osea reiniciar valores, botones, etc
def restart(button1,button2,button3,button4,button5,button6,button7,button8,button9,button10):
    global XorO
    global inquiry
    global check1X
    global check2X
    global check3X
    global check4X
    global check5X
    global check6X
    global check7X
    global check8X
    global check9X
    global check1O
    global check2O
    global check3O
    global check4O
    global check5O
    global check6O
    global check7O
    global check8O
    global check9O
    global canva1
    global canva2
    global canva3
    inquiry = (XorO%2)
    #sacar todas las x y o
    x1.place_forget()
    x2.place_forget()
    x3.place_forget()
    x4.place_forget()
    x5.place_forget()
    x6.place_forget()
    x7.place_forget()
    x8.place_forget()
    x9.place_forget()

    o1.place_forget()
    o2.place_forget()
    o3.place_forget()
    o4.place_forget()
    o5.place_forget()
    o6.place_forget()
    o7.place_forget()
    o8.place_forget()
    o9.place_forget()

    X.place_forget()
    O.place_forget()

    #sacar las celdas coloridas, si las hay
    canva1.place_forget()
    canva2.place_forget()
    canva3.place_forget()


    #poner botones que fueron presionados
    button1.place(width= 100, height= 100, x = 70, y= 80)
    button2.place(width= 100, height= 100, x = 190, y= 80)
    button3.place(width= 100, height= 100, x = 310, y= 80)
    button4.place(width= 100, height= 100, x = 70, y= 200)
    button5.place(width= 100, height= 100, x = 190, y= 200)
    button6.place(width= 100, height= 100, x = 310, y= 200)
    button7.place(width= 100, height= 100, x = 70, y= 320)
    button8.place(width= 100, height= 100, x = 190, y= 320)
    button9.place(width= 100, height= 100, x = 310, y= 320)
    button10.place(x = 70, y = 440, height = 50 , width= 100)

    #reiniciar los valores que indicarian al sistema victoria
    check1X= 0
    check2X= 0
    check3X= 0
    check4X= 0
    check5X= 0
    check6X= 0
    check7X= 0
    check8X= 0
    check9X= 0
    check1O= 0
    check2O= 0
    check3O= 0
    check4O= 0
    check5O= 0
    check6O= 0
    check7O= 0
    check8O= 0
    check9O= 0
    inquiry_followup()

def exit_main():
    main.destroy()


#Botones de X o O

                    #lambda es para tener mas de una funcion en un boton
xo1= Button(main,bg= "white", command= lambda:[Play1(),destroy(xo1),inquiry_followup()])
xo1.place(width= 100, height= 100, x = 70, y= 80)


xo2= Button(main,bg= "white", command= lambda:[Play2(),destroy(xo2),inquiry_followup()])
xo2.place(width= 100, height= 100, x = 190, y= 80)

xo3= Button(main,bg= "white", command= lambda:[Play3(),destroy(xo3),inquiry_followup()])
xo3.place(width= 100, height= 100, x = 310, y= 80)



xo4= Button(main,bg= "white", command= lambda:[Play4(),destroy(xo4),inquiry_followup()])
xo4.place(width= 100, height= 100, x = 70, y= 200)



xo5= Button(main,bg= "white", command= lambda:[Play5(),destroy(xo5),inquiry_followup()])
xo5.place(width= 100, height= 100, x = 190, y= 200)



xo6= Button(main,bg= "white", command= lambda:[Play6(),destroy(xo6),inquiry_followup()])
xo6.place(width= 100, height= 100, x = 310, y= 200)



xo7= Button(main,bg= "white", command= lambda:[Play7(),destroy(xo7),inquiry_followup()])
xo7.place(width= 100, height= 100, x = 70, y= 320)



xo8= Button(main,bg= "white", command= lambda:[Play8(),destroy(xo8),inquiry_followup()])
xo8.place(width= 100, height= 100, x = 190, y= 320)



xo9= Button(main,bg= "white", command= lambda:[Play9(),destroy(xo9),inquiry_followup()])
xo9.place(width= 100, height= 100, x = 310, y= 320)

#funciones de botones adicionales

#se hace que este boton se saque para que el usuario no pueda "ganar" mas de una vez
comprobar= Button(main, text= "Comprobar",command= lambda:[winner(),destroy(comprobar)])
comprobar.place(x = 70, y = 440, height = 50 , width= 100)

newgame= Button(main, text= "Nuevo juego", command= lambda:[restart(xo1,xo2,xo3,xo4,xo5,xo6,xo7,xo8,xo9,comprobar)])
newgame.place(x = 190, y = 440, height = 50 , width= 100)

salir= Button(main, text= "Salir",command = exit_main)
salir.place(x = 310, y = 440, height = 50 , width= 100)

main.mainloop()
