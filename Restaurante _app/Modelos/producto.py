class producto:

    def __init__(self,
        nombre: str,
        categoria: str,
        precio: float,
        stock: int
    ):
        # Identificadores descriptivos para almacenar
        # la información de cada producto

        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def mostrar_informacion(self) -> str:

        # Retorna una cadena de texto con la
        # información principal del producto

        return (
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio} | "
            f"Stock: {self.stock}"
        )

        # Tipo de dato lógico

        self.disponible = disponible

    def mostrar_informacion(self) -> str:

        # Retorna una cadena de texto con la
        # información principal del libro

        return (
            f"Título: {self.titulo} | "
            f"Autor: {self.autor} | "
            f"Páginas: {self.paginas}"
        )

    def __str__(self) -> str:

        # Representación en texto del objeto Libro

        return (
            f"{self.titulo} | "
            f"{self.autor} | "
            f"${self.precio}"
        )