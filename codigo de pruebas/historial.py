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
    conexion.close() ##Tanquem la connexió
##--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------##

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

##--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------##

def leer_historial():
    conexion = sqlite3.connect("historial.db")

    instruciones = conexion.cursor()

    instruciones.execute("SELECT * FROM operaciones") #Seleccionem totes les columnes de l'apartat operaciones

    historial = instruciones.fetchall() ##Recupera tots els valors dels resultats anteriors

    conexion.close()

    return historial

##--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------##

import tkinter as tk
from tkinter import ttk

def mostrar_historial(master):
    ventana = tk.Toplevel(master)
    ventana.title("Historial")
    ventana.geometry("1100x400")

    columnas = ("id", "nombre", "operacion",
                "ruta_origen", "ruta_destino", "fecha")

    tabla = ttk.Treeview(ventana, columns=columnas,
                        show="headings")

    for columna in columnas:
        tabla.heading(columna, text=columna)
        tabla.column(columna, width=170)

    tabla.pack(fill="both", expand=True)

    historial = leer_historial()

    for operacion in historial:
        tabla.insert("", "end", values=operacion)