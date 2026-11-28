# Escribe tu código aquí :-)
import tkinter
ventana = tkinter.Tk() #crear objecto
ventana.title("Mood check")
ventana.geometry("500x230") #x and y

etcheck = tkinter.Label(ventana,text ="Como te va?") # crea etiquetA
etcheck.place(x=200,y=50)

btbien = tkinter.Button(ventana,text="Bien",width=10)
btbien.place(x=120,y=120)

btmal = tkinter.Button(ventana,text="Mal",width=10)
btmal.place(x=280,y=120)

ventana.mainloop()
