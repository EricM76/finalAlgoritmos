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
from tabulate import tabulate

BOOKS_FILE = "libros.dat"
BOOKS_FILE_AUX = "librosAux.dat"
RECAUDATION_FILE = "librosRecaudacion.dat"

# Función para limpiar la pantalla
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

# Función para construir el mensaje
def build_message(message = ""):
    clear_screen()
    print(message.upper())
    input("Presione Enter para continuar...")
    clear_screen()

# Función para construir el título
def build_title(title):
    print(f"{'-' * len(title)}\n{title}\n{'-' * len(title)}")

# Función para preguntar si es sí o no
def ask_yes_no(prompt):
    response = input(prompt).lower()
    while response != "s" and response != "n":
        print("Respuesta inválida. Debe ingresar 's' o 'n'.")
        response = input(prompt).lower()
    return response == "s"

# Función para ordenar la lista de libros.
# field: 0 código, 1 título, 2 autor, 3 género, 4 precio, 5 vendidos
def sort_books_list(list_books, field=0):
    list_books.sort(key=lambda book: book[field])
    return list_books

# Funcion para crear el archivo
def create_books_file():
    if not os.path.isfile(BOOKS_FILE):
        with open(BOOKS_FILE, "wb"):
            build_message("Archivo de libros creado con éxito")
    else:
        print("El archivo de libros ya existe")
        if ask_yes_no("¿Desea crearlo nuevamente? (s/n): "):
            with open(BOOKS_FILE, "wb"):
                build_message("Archivo de libros creado con éxito")
        else:
            build_message("No se realizó la operación")   

# Función para cargar un nuevo libro
def load_new_book_record():
    clear_screen()
    with open(BOOKS_FILE, "ab") as file:
        build_title("Carga nuevo registro de libro")
        code = int(input("Ingrese el código del libro (0 para finalizar): "))
        while code != 0:
            book = list()
            book.append(code)
            title = input("Ingrese el título del libro: ").upper()
            book.append(title)
            author = input("Ingrese el autor del libro: ").upper()
            book.append(author)
            genre = input("Ingrese el género literario del libro: ").upper()
            book.append(genre)
            while True:
                try:
                    price = float(input("Ingrese el precio del libro: ").replace("$", "").replace(",", ""))
                    break
                except ValueError:
                    print("Precio inválido. Ingrese un número.")
            book.append(price)
            while True:
                try:
                    sold = int(input("Ingrese la cantidad de ejemplares vendidos: "))
                    break
                except ValueError:
                    print("Cantidad inválida. Ingrese un número entero.")
            book.append(sold)
            
            pickle.dump(book, file)
            build_message("Libro cargado con éxito")

            if not ask_yes_no("¿Desea cargar otro libro? (s/n): "):
                break
            code = int(input("Ingrese el código del libro (0 para finalizar): "))

# Función para consultar un registro de libro
def consult_book_record():
    if not os.path.isfile(BOOKS_FILE) or os.path.getsize(BOOKS_FILE) == 0:
        build_message("No hay libros cargados para consultar")
        return

    flag_another = True
    while flag_another:
        clear_screen()
        build_title("Consulta de registro de libro")
        while True:
            try:
                code = int(input("Ingrese el código del libro: "))
                break
            except ValueError:
                print("Código inválido. Ingrese un número entero.")

        book_found = False
        file_size = os.path.getsize(BOOKS_FILE)
        with open(BOOKS_FILE, "rb") as file:
            while file.tell() < file_size:
                book = pickle.load(file)
                if book[0] == code:
                    print("Código: ", book[0])
                    print("Título: ", book[1])
                    print("Autor: ", book[2])
                    print("Género: ", book[3])
                    print("Precio: $", book[4])
                    print("Cantidad de ejemplares vendidos: ", book[5])
                    book_found = True
                    break

        if not book_found:
            print("Libro no encontrado")

        flag_another = ask_yes_no("¿Desea consultar otro libro? (s/n): ")

def show_books_list():
    clear_screen()
    if not os.path.isfile(BOOKS_FILE) or os.path.getsize(BOOKS_FILE) == 0:
        build_message("No hay libros cargados para mostrar")
        return

    list_books = list()
    corrupt = False
    try:
        with open(BOOKS_FILE, "rb") as file:
            file_size = os.path.getsize(BOOKS_FILE)
            while file.tell() < file_size:
                book = pickle.load(file)
                list_books.append(book)
    except (EOFError, pickle.UnpicklingError):
        corrupt = True

    if not list_books:
        build_message("El archivo de libros está dañado y no se puede mostrar")
        return
    
    list_books = sort_books_list(list_books, 0)

    build_title("Listado de libros")
    headers = ["Código", "Título", "Autor", "Género", "Precio", "Vendidos"]
    print(tabulate(list_books, headers=headers, tablefmt="grid", floatfmt=".2f"))
    if corrupt:
        print("\nEl archivo está dañado. El listado puede estar incompleto.")
    input("Presione Enter para continuar...")

# Función para modificar un registro de libro
def modify_book_record():
    if not os.path.isfile(BOOKS_FILE) or os.path.getsize(BOOKS_FILE) == 0:
        build_message("No hay libros cargados para modificar")
        return

    flag_another = True
    while flag_another:
        clear_screen()
        build_title("Modificación de registro de libro")
        while True:
            try:
                code = int(input("Ingrese el código del libro a modificar: "))
                break
            except ValueError:
                print("Código inválido. Ingrese un número entero.")

        found_book = False
        modified = False
        try:
            file_size = os.path.getsize(BOOKS_FILE)
            with open(BOOKS_FILE, "rb") as file, open(BOOKS_FILE_AUX, "wb") as file_aux:
                while file.tell() < file_size:
                    book = pickle.load(file)
                    if book[0] == code and not found_book:
                        found_book = True
                        build_title("Libro encontrado:")
                        print("Código: ", book[0])
                        print("Título: ", book[1])
                        print("Autor: ", book[2])
                        print("Género: ", book[3])
                        print("Precio: $", book[4])
                        print("Cantidad de ejemplares vendidos: ", book[5])
                        print("Puede modificar el género literario, el precio y la cantidad de ejemplares vendidos.")

                        if ask_yes_no("¿Desea modificar el género literario? (s/n): "):
                            new_genre = input("Ingrese el nuevo género literario: ").upper()
                            book[3] = new_genre
                            modified = True

                        if ask_yes_no("¿Desea modificar el precio? (s/n): "):
                            while True:
                                try:
                                    new_price = float(input("Ingrese el nuevo precio: ").replace("$", "").replace(",", ""))
                                    break
                                except ValueError:
                                    print("Precio inválido. Ingrese un número.")
                            book[4] = new_price
                            modified = True

                        if ask_yes_no("¿Desea modificar la cantidad de ejemplares vendidos? (s/n): "):
                            while True:
                                try:
                                    new_sold = int(input("Ingrese la nueva cantidad de ejemplares vendidos: "))
                                    break
                                except ValueError:
                                    print("Cantidad inválida. Ingrese un número entero.")
                            book[5] = new_sold
                            modified = True

                    pickle.dump(book, file_aux)
        except (EOFError, pickle.UnpicklingError):
            if os.path.isfile(BOOKS_FILE_AUX):
                os.remove(BOOKS_FILE_AUX)
            build_message("El archivo de libros está dañado y no se puede modificar")
            return

        if found_book and modified:
            os.remove(BOOKS_FILE)
            os.rename(BOOKS_FILE_AUX, BOOKS_FILE)
            build_message("Libro modificado con éxito")
        else:
            if os.path.isfile(BOOKS_FILE_AUX):
                os.remove(BOOKS_FILE_AUX)
            if found_book:
                print("No se realizaron modificaciones")
            else:
                print("Libro no encontrado")

        flag_another = ask_yes_no("¿Desea modificar otro libro? (s/n): ")

# Función para calcular la recaudación total por libro
def calculate_book_recaudation():
    if not os.path.isfile(BOOKS_FILE) or os.path.getsize(BOOKS_FILE) == 0:
        build_message("No hay libros cargados para calcular la recaudación")
        return
    
    clear_screen()
    build_title("Cálculo de recaudación total por libro")
    records_list = list()
    try:
        file_size = os.path.getsize(BOOKS_FILE)
        with open(BOOKS_FILE, "rb") as file, open(RECAUDATION_FILE, "wb") as file_recaudation:
            while file.tell() < file_size:
                book = pickle.load(file)
                books_list = list()
                total_book_recaudation = book[4] * book[5]

                books_list.append(book[0])
                books_list.append(book[1])
                books_list.append(total_book_recaudation)

                pickle.dump(books_list, file_recaudation)
                records_list.append(books_list)
    except (EOFError, pickle.UnpicklingError):
        if os.path.isfile(RECAUDATION_FILE):
            os.remove(RECAUDATION_FILE)
        build_message("El archivo de libros está dañado y no se puede calcular la recaudación")
        return

    headers = ["Código", "Título", "Recaudación"]
    print(tabulate(records_list, headers=headers, tablefmt="grid", floatfmt=".2f"))
    input("Presione Enter para continuar...")

# Función para generar el informe de libros por género literario
def generate_books_report():
    if not os.path.isfile(BOOKS_FILE) or os.path.getsize(BOOKS_FILE) == 0:
        build_message("No hay libros cargados para generar el informe")
        return

    clear_screen()
    list_books = list()
    corrupt = False
    try:
        file_size = os.path.getsize(BOOKS_FILE)
        with open(BOOKS_FILE, "rb") as file:
            while file.tell() < file_size:
                book = pickle.load(file)
                list_books.append(book)
    except (EOFError, pickle.UnpicklingError):
        corrupt = True

    if not list_books:
        build_message("El archivo de libros está dañado y no se puede generar el informe")
        return

    list_books = sort_books_list(list_books, 0)
    list_books = sort_books_list(list_books, 3)

    build_title("Informe de libros por género literario")
    headers = ["Cód", "Título", "Autor", "Precio", "Vendidos"]
    index = 0
    while index < len(list_books):
        genre = list_books[index][3]
        rows = list()
        total_sold = 0
        total_recaudation = 0.0

        while index < len(list_books) and list_books[index][3] == genre:
            book = list_books[index]
            sold = book[5]
            total_sold += sold
            total_recaudation += book[4] * sold
            rows.append([book[0], book[1], book[2], book[4], sold])
            index += 1

        print(f"Género literario: {genre}")
        print(tabulate(rows, headers=headers, tablefmt="grid", floatfmt=".2f"))
        print(f"Total de ejemplares vendidos: {total_sold}")
        print(f"Recaudación total: {total_recaudation:.2f}\n")

    if corrupt:
        print("El archivo está dañado. El informe puede estar incompleto.")
    input("Presione Enter para continuar...")

# Función para mostrar el menú
def show_menu():
    option = 1
    while option != 8:
        clear_screen()
        build_title("Menú de opciones")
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
            load_new_book_record()
            #build_message("En desarrollo...")
        elif option == 3:
            consult_book_record()
            #build_message("En desarrollo...")
        elif option == 4:
            show_books_list()
            #build_message("En desarrollo...")
        elif option == 5:
            modify_book_record()
            #build_message("En desarrollo...")
        elif option == 6:
            calculate_book_recaudation()
            #build_message("En desarrollo...")
        elif option == 7:
            generate_books_report()
            #build_message("En desarrollo...")
        elif option == 8:
            print("Gracias por usar el programa. ¡Hasta luego!")
            break
        else:
            build_message("Opción inválida. Debe ingresar un número entre 1 y 8.")

# Función principal
def main():
    show_menu()

main()