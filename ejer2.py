import tkinter

ventana= tkinter.Tk()
ventana.title("Nuevo registro")
ventana.geometry("350x230")

correo= tkinter.Label(ventana,text = "Correo")
correo.place(x= 50, y = 40)

user= tkinter.Label(ventana,text = "Usuario")
user.place(x= 45, y = 80)

clave=tkinter.Label(ventana,text = "Clave")
clave.place(x= 55, y = 120)

clave2= tkinter.Label(ventana,text = "Repetir clave")
clave2.place(x= 15, y = 160)

entcorreo= tkinter.Entry(ventana,width= 25)
entcorreo.place(x= 100, y = 41)

entuser= tkinter.Entry(ventana,width= 15)
entuser.place(x= 100, y = 81)

entclave= tkinter.Entry(ventana,width= 15)
entclave.place(x= 100, y = 121)

entclave2= tkinter.Entry(ventana,width= 15)
entclave2.place(x= 100, y = 161)


crear= tkinter.Button(ventana,text="Crear",width=10)
crear.place(x= 80, y = 195)

cancelar= tkinter.Button(ventana,text="Cancelar",width=10)
cancelar.place(x=180, y = 195)


ventana.mainloop() #very important.............
