import tkinter

ventana = tkinter.Tk()
ventana.title("log in")
ventana.geometry("300x230")

user= tkinter.Label(ventana,text = "Usuario")
user.place(x= 50, y = 100)

clave= tkinter.Label(ventana,text = "Clave")
clave.place(x= 50, y = 140)

entry= tkinter.Entry(ventana, width= 15)
entry.place(x = 100, y = 100)

entry2= tkinter.Entry(ventana, width= 15)
entry2.place(x = 100, y = 140)

ini= tkinter.Button(ventana, text = "iniciar", width= 10)
ini.place(x = 60, y = 180)

new= tkinter.Button(ventana, text = "Nuevo", width= 10)
new.place(x = 160, y = 180)

img= tkinter.PhotoImage(file="logo_lec.gif")
etimg= tkinter.Label(ventana,image= img)
etimg.place(x = 40, y = 10)

ventana.mainloop() #very important.............
