import sqlite3

def crear_historial():
    conexion = sqlite3.connect("historial.db") ##Crea un funció que obrirà la base de dades si estava ja creada o es crearà si encara no exitia 

    instruciones = conexion.cursor() ##Permet exectuar instruccions SQL

    instruciones.execute("""CREATE TABLE IF NOT EXISTS operaciones(
            numero INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            operacion TEXT,
            lugar_origen TEXT,
            lugar_destino TEXT,
            fecha TEXT)""") ##Creem els components del historial

    conexion.commit() ##Confirma tots els canvis fets
    conexion.close() ##Tanquem la connexio
##----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

from datetime import datetime ##Per obtenir la data y hora exacta

def guardar_operacion(nombre, operacion, origen, destino):
    conexion = sqlite3.connect("historial.db")

    instruciones = conexion.cursor()

    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    instruciones.execute("""INSERT INTO operaciones(
        nombre, operacion, lugar_origen, lugar_destino, fecha)
        VALUES(?, ?, ?, ?, ?)""", (nombre, operacion, origen, destino, fecha))

    conexion.commit()
    conexion.close()

##----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def leer_historial():
    conexion = sqlite3.connect("historial.db")

    instruciones = conexion.cursor()

    instruciones.execute("SELECT * FROM operaciones") #Seleccionem totes les columnes de l'apartat operaciones

    historial = instruciones.fetchall() ##Recupera tots els valors dels resultats anteriors

    conexion.close()

    return historial

##----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

import tkinter as tk
from tkinter import ttk

def mostrar_historial(master):
    ventana = tk.Toplevel(master)
    ventana.title("Historial")
    ventana.geometry("1100x400")

    columnas = ("Nom","Operació","Lloc Origen","Lloc Destinatari","Data")

    tabla = ttk.Treeview(ventana, columns=columnas, show="headings")

    for c in columnas:
        tabla.heading(c, text=c)

    tabla.column("Nom", width = 150)
    tabla.column("Operació", width = 120)
    tabla.column("Lloc Origen", width = 300)
    tabla.column("Lloc Destinatari", width = 300)
    tabla.column("Data", width = 120)
    tabla.pack(fill="both", expand=True)

    historial = leer_historial()

    for c in historial:
        tabla.insert("","end",values=c[1:])

##----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

##Codi de proba

crear_historial()

guardar_operacion(
    "foto.png",
    "Comprimir",
    "C:/Fotos/foto.png",
    "C:/Archivos/foto.MKI"
)

guardar_operacion(
    "texto.MKI",
    "Descomprimir",
    "C:/Archivos/texto.MKI",
    "C:/Documentos/texto.txt"
)

print(leer_historial())

master = tk.Tk()

mostrar_historial(master)

master.mainloop()