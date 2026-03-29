from archivos import *
from diccionario import clientes
def menu():
    while True:
        print("1. Crear cliente") 
        print("2. Listar clientes")
        print("3. Buscar cliente")
        print("4. Actualizar cliente")
        print("5. Eliminar cliente")
        print("6. Salir")

opcion = input("Que opcion desea elegir: ")

if opcion == "1":
            print("Bienvendido")
            cliente_ID = int(input("Ingrese su ID o CC: "))
            
            Nombre_cliente = input("ingrese su Nombre: ")
        
            Edad = int(input("Ingrese su edad: "))
            
            if Edad <= 15:
                print("no puedes entrar solo mayores de 17")
            else:
                print("si puede ingresar")

elif opcion == "2":
            listar_clientes(clientes)

elif opcion == "3":
            cliente_ID = int(input("Ingrese el ID del cliente que desea buscar: "))
            buscar_cliente(clientes, cliente_ID)

elif opcion == "4":
    cliente_ID = int(input("Ingrese el ID del cliente que desea actualizar: "))
    actualizar_cliente(clientes, cliente_ID)

elif opcion == "5":
    cliente_ID = int(input("Ingrese el ID del cliente que desea eliminar: "))
    eliminar_cliente(clientes, cliente_ID)

elif opcion == "6":
    print("Gracias por usar el programa. ¡Hasta luego!")

else:
    print("Opcion no valida, por favor elija una opcion del 1 al 6")
