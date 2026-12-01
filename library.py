'''
Requisitos de implementación:

La librería de la ciudad almacena en un archivo llamado libros.dat la información relacionada con los libros disponibles para la venta. 

Los registros de libros almacenados mantienen la siguiente estructura: 
- código de libro (entero), 
- título (cadena de caracteres), 
- autor (cadena de caracteres), 
- género literario (cadena de caracteres), 
- precio (real) y 
- cantidad de ejemplares vendidos (entero).

'''
import os
import pickle

BOOKS_FILE = "libros.dat"
RECAUDATION_FILE = "librosRecaudacion.dat"

# Función para limpiar la pantalla
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# Función para construir el mensaje
def build_message(message):
    clear_screen()
    print(message.upper())
    input("Presione Enter para continuar...")
    clear_screen()

# Funcion para crear el archivo
def create_books_file():
    if not os.path.isfile(BOOKS_FILE):
        with open(BOOKS_FILE, "wb"):
            build_message("Archivo de libros creado con éxito")
    else:
        print("El archivo de libros ya existe")
        response = input("¿Desea crearlo nuevamente? (s/n): ").lower()
        
        while response != "s" and response != "n":
            print("Respuesta inválida. Debe ingresar 's' o 'n'.")
            response = input("¿Desea crearlo nuevamente? (s/n): ")
        
        if response == "s":
            with open(BOOKS_FILE, "wb"):
                build_message("Archivo de libros creado con éxito")
        else:
            build_message("No se realizó la operación")

# Función para mostrar el menú
def show_menu():
    clear_screen()
    option = 1
    while option != 8:
        print("-" * 20)
        print("Menú de opciones")
        print("-" * 20)
        print("\n")
        print("1. Crear archivo de libros")
        print("2. Cargar nuevo libro")
        print("3. Consultar registros de libros")
        print("4. Mostrar listado de libros en formato tabla")
        print("5. Modificar registro de libro")
        print("6. Calcular recaudación total por libro")
        print("7. Generar informe de libros")
        print("8. Salir\n")
        
        while True:
            try:
                option = int(input("Seleccione la opción deseada: "))
                break
            except ValueError:
                print("Opción inválida. Debe ingresar un número entre 1 y 8.")
        
        if option == 1:
            create_books_file()
            #build_message("En desarrollo...")
        elif option == 2:
            #load_new_book_record()
            build_message("En desarrollo...")
        elif option == 3:
            #consult_book_record()
            build_message("En desarrollo...")
        elif option == 4:
            #show_books_list()
            build_message("En desarrollo...")
        elif option == 5:
            #modify_book()
            build_message("En desarrollo...")
        elif option == 6:
            #calculate_book_recaudation()
            build_message("En desarrollo...")
        elif option == 7:
            #generate_books_report()
            build_message("En desarrollo...")
        elif option == 8:
            print("Gracias por usar el programa. ¡Hasta luego!")
            break
        else:
            build_message("Opción inválida. Debe ingresar un número entre 1 y 8.")

# Función principal
def main():
    show_menu()

main()