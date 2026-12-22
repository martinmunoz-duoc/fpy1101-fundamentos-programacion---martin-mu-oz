peliculas = {'p101': ['luz de noche', 'accion', 90, 'c', 'ingles', true],
'p200': ['ultimo amanecer', 'terror', 100, 'b', 'español', false],
'p151': ['cartas de san valentin', 'romance', 110, 'a', 'frances', false]}lista = []

def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_cupos(cupos):
    try:
        edad = int(edad)
        return edad > 0
    except ValueError:
        return False


def validar_precio(precio):
    try:
        precio = float(precio)
        return precio > 0
    except ValueError:
        return False


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar pelicula")
    print("2. Busqueda de peliculas")
    print("3. Eliminar pelicula")
    print("4. Mostrar cupos de genero")
    print("5. Actualizar precio de pelicula")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion >= 1 and opcion <= 6:
                return opcion
            else:
                print("Error: Ingrese una opción entre 1 y 6.")

        except ValueError:
            print("Error: Debe ingresar un número entero.")


def agregar_pelicula(lista):
    print("\n=== AGREGAR PELICULA ===")

    nombre = input("Ingrese el nombre completo: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío.")
        return

    try:
        cupos = int(input("Ingrese los cupos: "))

        if not validar_cupos(cupos):
            print("Error: los cupos debe ser un entero mayor que cero.")
            return

    except ValueError:
        print("Error: los cupos debe ser un número entero.")
        return

    try:
        precio = float(input("Ingrese el precio: "))

        if not validar_precio(precio):
            print("Error: El precio debe ser un número mayor que cero.")
            return

    except ValueError:
        print("Error: El precio debe ser un número decimal.")
        return

    nueva_pelicula = {
        "nombre": nombre.strip(),
        "cupos": cupos,
        "precio": precio,
        "activo": False
    }

    
    lista.append(nueva_pelicula)

    print("pelicula registrada correctamente.")


def busqueda_de_peliculas(lista, nombre, precio):
    for posicion in range(len(lista)):
        if lista[posicion]["nombre"][precio] == nombre:
            return posicion

    return -1


def eliminar_pelicula(lista):
    print("\n=== ELIMINAR PELICULA ===")

    nombre = input("Ingrese el nombre de la pelicula: ")

    posicion = busqueda_de_peliculas (lista, nombre)

    if posicion != -1:
        lista.pop(posicion)
        print("pelicula eliminada correctamente.")
    else:
        print(f"la pelicula '{nombre}' no se encuentra registrada.")


def mostrar_cupos_de_genero(lista):
    for peliculas in lista:
        input("Ingrese el genero: ")
        input("Ingrese el numero de cupos: ",cupos)
        if peliculas["cupos"] >= 1:
            peliculas["activo"] = True
        else:
            peliculas["activo"] = False

    print("Estado de los cupos actualizado correctamente.")
    print ("Cupos en total:", cupos)

def actualizar_precio_de_pelicula(lista):
    actualizar_estado(lista)

    print("\n=== LISTA DE PELICULAS ===")

    input("Inserta el nombre de la pelicula: ")
    if nombre > 0:
    print("Nombre ingresado correctamente", nombre)
    except ValueError
    print("No se acepta una pelicula sin nombre")
    return opcion 4:
    input("Ingrese el nuevo precio: ")
    elif precio > 0:
    print ("Precio actualizado correctamente", precio)
    except ValueError
    print("El precio debe ser un numero mayor a cero")
    except ValueError
    print("El precio no debe tener letras, solo numeros")
    return opcion 4:
def programa_principal():

    while True:

        mostrar_menu()

        opcion = leer_opcion()

        if opcion == 1:

            agregar_pelicula (lista)

        elif opcion == 2:

            nombre = input("Ingrese el nombre de la pelicula a buscar: ")

            posicion = busqueda_de_peliculas(peliculas, nombre)

            if posicion != -1:
                print("\nPelicula encontrada:")
                print("Posición:", posicion)
                print("Nombre:", peliculas[posicion]["nombre"])
                print("Cupos:", peliculas[posicion]["cupos"])
                print("Precio:", peliculas[posicion]["precio"])
                print("Activo:", peliculas[posicion]["activo"])

            else:
                print("pelicula no encontrada.")

        elif opcion == 3:

            eliminar_pelicula(peliculas)

        elif opcion == 4:

            mostrar_cupos_de_genero(peliculas)

        elif opcion == 5:

            actualizar_precio_de_pelicula(peliculas)

        elif opcion == 6:

            print("\nGracias por usar el sistema. Vuelva Pronto")
            break


programa_principal()
