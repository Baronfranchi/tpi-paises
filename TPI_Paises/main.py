import csv

def cargar_paises(nombre_archivo):
    paises = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                paises.append({
                    "nombre": fila["nombre"],
                    "poblacion": int(fila["poblacion"]),
                    "superficie": int(fila["superficie"]),
                    "continente": fila["continente"]
                })
    except FileNotFoundError:
        print("Archivo no encontrado.")
    return paises


def mostrar_paises(paises):
    if len(paises) == 0:
        print("No hay países cargados.")
        return

    for pais in paises:
        print(
            f"{pais['nombre']} | "
            f"Población: {pais['poblacion']} | "
            f"Superficie: {pais['superficie']} | "
            f"Continente: {pais['continente']}"
        )


def agregar_pais(paises):
    nombre = input("Nombre: ")

    for pais in paises:
        if pais["nombre"].lower() == nombre.lower():
            print("El país ya existe.")
            return

    poblacion = int(input("Población: "))
    superficie = int(input("Superficie: "))
    continente = input("Continente: ")

    paises.append({
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    })

    print("País agregado correctamente.")


def buscar_pais(paises):
    nombre = input("Ingrese nombre: ").lower()

    encontrados = []

    for pais in paises:
        if nombre in pais["nombre"].lower():
            encontrados.append(pais)

    mostrar_paises(encontrados)


def estadisticas(paises):
    mayor = max(paises, key=lambda x: x["poblacion"])
    menor = min(paises, key=lambda x: x["poblacion"])

    promedio_poblacion = (
        sum(p["poblacion"] for p in paises) / len(paises)
    )

    promedio_superficie = (
        sum(p["superficie"] for p in paises) / len(paises)
    )

    print("\nESTADÍSTICAS")
    print(
        f"Mayor población: "
        f"{mayor['nombre']} ({mayor['poblacion']})"
    )

    print(
        f"Menor población: "
        f"{menor['nombre']} ({menor['poblacion']})"
    )

    print(
        f"Promedio población: "
        f"{promedio_poblacion:.2f}"
    )

    print(
        f"Promedio superficie: "
        f"{promedio_superficie:.2f}"
    )


paises = cargar_paises("paises.csv")

while True:
    print("\n===== MENÚ =====")
    print("1- Mostrar países")
    print("2- Agregar país")
    print("3- Buscar país")
    print("4- Estadísticas")
    print("5- Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        mostrar_paises(paises)

    elif opcion == "2":
        agregar_pais(paises)

    elif opcion == "3":
        buscar_pais(paises)

    elif opcion == "4":
        estadisticas(paises)

    elif opcion == "5":
        break

    else:
        print("Opción inválida.")