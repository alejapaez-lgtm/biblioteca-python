from libro import Libro
from excepciones import (
    LibroNoEncontradoError,
    LibroPrestadoError,
    CodigoInvalidoError
)


class Biblioteca:
    def __init__(self):
        self.libros = []

    def validar_codigo(self, codigo):
        if not codigo.isdigit() or len(codigo) > 2:
            raise CodigoInvalidoError(
                "Error: Solo se permiten números de máximo 2 dígitos."
            )

    def agregar_libro(self, titulo, autor, codigo):
        self.validar_codigo(codigo)

        libro = Libro(titulo, autor, codigo)
        self.libros.append(libro)

        print("\nLibro agregado correctamente.\n")

    def mostrar_libros(self):
        if not self.libros:
            print("\nNo hay libros registrados.\n")
            return

        print("\nLISTA DE LIBROS")
        print("-" * 50)

        for libro in self.libros:
            print(libro)

        print()

    def buscar_libro(self, codigo):
        for libro in self.libros:
            if libro.codigo == codigo:
                return libro

        raise LibroNoEncontradoError(
            "No se encontró un libro con ese código."
        )

    def prestar_libro(self, codigo):
        libro = self.buscar_libro(codigo)

        if not libro.disponible:
            raise LibroPrestadoError(
                "El libro ya se encuentra prestado."
            )

        libro.disponible = False

        print("\nLibro prestado correctamente.\n")

    def devolver_libro(self, codigo):
        libro = self.buscar_libro(codigo)

        libro.disponible = True

        print("\nLibro devuelto correctamente.\n")