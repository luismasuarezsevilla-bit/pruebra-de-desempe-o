from diccionario import clientes
from menu import menu
from archivos import listar_clientes, buscar_cliente, actualizar_cliente, eliminar_cliente, guardar_clientes

def listar_clientes(clientes):
    if not clientes:
        print("Aun no hay clientes registrados")
        return
    
    print("Lista de clientes:")
    for cliente in clientes:
        print(f"nombre: {cliente['nombre']}")
        print(f"edad: {cliente['edad']}")
        print(f"ID: {cliente['ID']}")
        print("------------------------")

def buscar_cliente(clientes, cliente_ID):
    for cliente in clientes:
        if cliente['ID'] == cliente_ID:
            print(f"nombre: {cliente['nombre']}")
            print(f"edad: {cliente['edad']}")
            print(f"ID: {cliente['ID']}")
            return
    
    print("Cliente no encontrado")

def actualizar_cliente(clientes, cliente_ID):   
    for cliente in clientes:
        if cliente['ID'] == cliente_ID:
            nuevo_nombre = input("ingrese el nuevo nombre del cliente: ")
            nueva_edad = int(input("ingrese la nueva edad del ciente: "))
            cliente['nombre'] = nuevo_nombre
            cliente['edad'] = nueva_edad
            print("cliente actualizado correctamente")
            return

def eliminar_cliente(clientes, cliente_ID):
    for cliente in clientes:
        if cliente['ID'] == cliente_ID:
            clientes.remove(cliente)
            print("cliente eliminado correctamente")
            return
    print("cliente no encontrado")

def guardar_clientes(clientes):
    with open("clientes.txt", "w") as archivo:
        for cliente in clientes:
            archivo.write(f"{cliente['ID']},{cliente['nombre']},{cliente['edad']}\n")

