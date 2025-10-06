from datetime import datetime

print("****************************************")
print("**        BIENVENIDO A                **")
print("**   LA TIENDA DE MASCOTAS            **")
print("****************************************")

inventario = {
    "Perro": 10,
    "Gatos": 8,
    "Pájaros": 25,
    "Iguanas": 2
}

animales_totales  = 0
for val in inventario.values():
    animales_totales += val

print("Por favor ingresa su nombre:")
nombre = input()
print("Por favor escriba su apellido:")
apellido = input()

#Concatenacion
nombre_completo = nombre + " " + apellido

print("Gracias por visitarnos, ", nombre_completo)

compras = []

def mostrar_menu():
    print("")
    print("=================================")
    print("Selecciona la opción que deseas:")
    print("1: Conocer cuantos animales tiene la tienda")
    print("2: Adoptar un animal")
    print("3: Mostrar compras")
    print("4: Salir del programa")

def mostrar_inventario():
    print("***** INVENTARIO *****")
    for llave, valor in inventario.items():
        print(f"     {llave}: {valor}")
    print("En total tenemos", animales_totales, "animales")

def comprar_animal():
    carrito = []

    while True:
        print("Que animal quieres adoptar? Solo puedes eligir uno de cada especie")
        print("Escribe F para terminar la lista, o V para ver tu carrito")
        animal = input()
        
        if animal == "F": break

        if animal == "V":
            print(f"Tu carrito de compras contiene{carrito}")
            continue

        if animal not in inventario:
            print(f"Lo sentimos, no contamos con el animal {animal}")
        elif inventario[animal] == 0:
            print(f"Lo sentimos, o tenemos en existencia el animal {animal}")

        elif animal not in carrito:
            carrito.append(animal)

        else:
            print("Ese animal ya se encuentra en el carrito")
        #print("Has adoptado a un", animal)

    print("El contenido de tu carrito es")
    for animal in carrito:
        print("    ", animal)
        inventario[animal] -= 1

    #Agregar esta compra a la lista de la compra
    fecha = datetime.now()
    compras.append( (nombre, carrito, fecha) )

def mostrar_compras():
    print("")
    print("******* COMPRAS REALIZADAS ********")
    for compra in compras: #compras es una tupla que tiene nombre, carrito, fecha
        print(f"     {compra[0]} compró {compra[1]} en {compra[2]}")
    

while True:
    mostrar_menu()
    respuesta = int(input())

    if respuesta == 1:
        mostrar_inventario()
    elif respuesta == 2:
        comprar_animal()
    elif respuesta == 3:
        mostrar_compras()
    elif respuesta == 4:
        print("Saliendo del programa")
        break