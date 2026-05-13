class Libro:
    def __init__(self, titulo, autor, codigo):
        self.titulo = titulo
        self.autor = autor
        self.codigo = codigo
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"

        return (
            f"Código: {self.codigo} | "
            f"Título: {self.titulo} | "
            f"Autor: {self.autor} | "
            f"Estado: {estado}"
        )