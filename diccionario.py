from archivos import listar_clientes, buscar_cliente, actualizar_cliente, eliminar_cliente, guardar_clientes
from diccionario import *
import json

clientes = {
    "1": {"ID": 1102817510, "Nombre": "Luis", "Edad": 20},
    "2": {"ID": 1204966631, "Nombre": "Maria", "Edad": 18},
    "3": {"ID": 1102658902, "Nombre": "Daniel", "Edad": 30}
}

def json_clientes(clientes):
    with open("clientes.json", "w") as archivo:
        json.dump(clientes, archivo)
    for cliente in clientes:
        print(f"nombre: {cliente['Nombre']}")
        print(f"edad: {cliente['Edad']}")
        print(f"ID: {cliente['ID']}")
        print("------------------------")
