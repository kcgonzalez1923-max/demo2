import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.title("confirmar salida")

def confirmar_salida():  #Preguntar antes de cerrar la ventana
    if messagebox.askyesno("salir", "¿Desea salir de la aplicación?"):      #Preguntar al usuario
        ventana.destroy()  #Cerrar la ventana si el usuario confirma

ttk.Button(ventana, text="salir", command=confirmar_salida).pack(padx=30, pady=25)  #Empaquetar el boton de salida
ventana.protocol("WM_DELETE_WINDOW", confirmar_salida)  #Asociar la función de confirmación al evento de cierre de ventana
ventana.mainloop() #Iniciar el bucle principal de la ventana