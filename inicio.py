from biblioteca import Biblioteca
from excepciones import (
    LibroNoEncontradoError,
    LibroPrestadoError,
    CodigoInvalidoError
)


biblioteca = Biblioteca()


while True:
    try:
        print("=" * 40)
        print(" SISTEMA DE BIBLIOTECA ")
        print("=" * 40)
        print("1. Agregar libro")
        print("2. Mostrar libros")
        print("3. Prestar libro")
        print("4. Devolver libro")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            titulo = input("Ingrese el título: ")
            autor = input("Ingrese el autor: ")
            codigo = input("Ingrese código (máximo 2 dígitos): ")

            biblioteca.agregar_libro(titulo, autor, codigo)

        elif opcion == "2":
            biblioteca.mostrar_libros()

        elif opcion == "3":
            codigo = input("Ingrese el código del libro: ")
            biblioteca.prestar_libro(codigo)

        elif opcion == "4":
            codigo = input("Ingrese el código del libro: ")
            biblioteca.devolver_libro(codigo)

        elif opcion == "5":
            print("\nPrograma finalizado.\n")
            break

        else:
            print("\nOpción inválida.\n")

    except CodigoInvalidoError as error:
        print(f"\n{error}\n")

    except LibroNoEncontradoError as error:
        print(f"\n{error}\n")

    except LibroPrestadoError as error:
        print(f"\n{error}\n")

    except Exception as error:
        print(f"\nOcurrió un error inesperado: {error}\n")