import csv
import os

ARCHIVO = "data/mantenimientos.csv"


def crear_archivo():
    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.isfile(ARCHIVO):
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                ["Equipo", "Fecha", "Técnico", "Horas", "Observaciones"]
            )


def registrar_mantenimiento():
    equipo = input("Equipo: ")
    fecha = input("Fecha (dd/mm/yyyy): ")
    tecnico = input("Técnico: ")
    horas = input("Horas trabajadas: ")
    observaciones = input("Observaciones: ")

    with open(ARCHIVO, "a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(
            [equipo, fecha, tecnico, horas, observaciones]
        )

    print("\n✅ Mantenimiento registrado correctamente.\n")


def mostrar_historial():
    print("\n===== HISTORIAL =====\n")

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        lector = csv.reader(archivo)

        for fila in lector:
            print(" | ".join(fila))

    print()


def buscar_equipo():
    nombre = input("Nombre del equipo: ").lower()

    encontrado = False

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            if nombre in fila["Equipo"].lower():
                print("\n-----------------------")
                print(f"Equipo: {fila['Equipo']}")
                print(f"Fecha: {fila['Fecha']}")
                print(f"Técnico: {fila['Técnico']}")
                print(f"Horas: {fila['Horas']}")
                print(f"Observaciones: {fila['Observaciones']}")
                encontrado = True

    if not encontrado:
        print("\nNo se encontraron registros.\n")


def menu():
    crear_archivo()

    while True:
        print("===== MAINTENANCE LOG =====")
        print("1. Registrar mantenimiento")
        print("2. Mostrar historial")
        print("3. Buscar equipo")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_mantenimiento()

        elif opcion == "2":
            mostrar_historial()

        elif opcion == "3":
            buscar_equipo()

        elif opcion == "4":
            print("Hasta luego.")
            break

        else:
            print("Opción inválida.\n")


if __name__ == "__main__":
    menu()