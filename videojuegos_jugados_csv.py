import os


def addRowToCSV(array, rutaFichero):
    info = ""
    for i in range(len(array) - 1):
        info += f"{array[i]},"
    info += f"{array[-1]}\n"
    with open(rutaFichero, "a") as f:
        f.write(info)

rutaFichero = "videojuegos.csv"

if os.path.exists(rutaFichero):
    print("Archivo ya existe")
else:
    open(rutaFichero, "w").close()
    addRowToCSV(("Videojuego", "Horas jugadas", "Valoración"), rutaFichero)

menu = True

try:
    while menu:
        print("\nMenú\n1. Añadir videojuego\n2. Buscar videojuego\n")

        opcion = input("Elige opción 1-2:\n")

        if opcion == "1":
            entrada = input("Dime el videojuego (Videojuego, Horas jugadas, Valoración):")
            tupla = tuple(entrada.split(","))
            if len(tupla) == 3:
                addRowToCSV(tupla, rutaFichero)
                print("Videojuego agregado correctamente")
            else:
                print("Ingresa los valores separados por comas")

        elif opcion == "2":
            videojuego = input("Dime el videojuego que quieres apuntar a la lista:\n").lower()
            existe = False
            fila_encontrada = None

            with open(rutaFichero, "r") as f:
                for linea in f:
                    linea = linea.strip()
                    fila = tuple(linea.split(","))
                    if fila[0].lower() == videojuego:
                        existe = True
                        fila_encontrada = fila
            if existe:
                print("Videojuego encontrado:", fila_encontrada)
            else:
                print("Videojuego no encontrado")
        else:
            print("No válido")

except KeyboardInterrupt:
    print("\nSaliendo...")
