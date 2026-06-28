from servicios.restaurante import cliente, producto
from servicios.restaurante import Restaurante


def main():

    # Importación de clases desde otros módulos
    # para reutilizar código organizado

    # CREACIÓN DE OBJETOS CLIENTE

    cliente1 = cliente(
        "Carlos López",
        "carlos@correo.com",
        20,
        True
    )

    cliente2 = cliente(
        "Ana Torres",
        "ana@correo.com",
        22,
        True
    )


    # CREACIÓN DE OBJETOS PRODUCTO

    producto1 = producto.cliente.producto(
        "Pizza Margherita",
        "Italiana",
        15.99,
        10
    )

    producto2 = producto.cliente.producto(
        "Hamburguesa Clásica",
        "Americana",
        12.50,
        15
    )


    # Creación de un objeto Restaurante

    restaurante = Restaurante()


    # Registro de objetos en las listas
    # del restaurante

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)


    # Visualización de la información
    # almacenada en las listas

    print("=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()

    print("\n=== PRODUCTOS REGISTRADOS ===")
    restaurante.mostrar_productos()


# Punto de inicio del programa

if __name__ == "__main__":
    main(
        250,
        15.99,
        True
    )

    producto2 = producto(
        "Programación Orientada a Objetos",
        "María Gómez",
        "ISBN002",
        320,
        18.50,
        True
    )


    # CREACIÓN DE OBJETOS CLIENTE

    cliente1 = cliente(
        "Carlos López",
        "carlos@correo.com",
        20,
        True
    )

    cliente2 = cliente(
        "Ana Torres",
        "ana@correo.com",
        22,
        True
    )


    # Creación de un objeto Restaurante

    restaurante = Restaurante()


    # Registro de objetos en las listas
    # del restaurante

    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    restaurante.agregar_producto(producto)
    restaurante.agregar_producto(producto2)


    # Visualización de la información
    # almacenada en las listas

    print("=== CLIENTES REGISTRADOS ===")
    restaurante.mostrar_clientes()

    print("\n=== PRODUCTOS REGISTRADOS ===")
    restaurante.mostrar_productos()


# Punto de inicio del programa

if __name__ == "__main__":
    main()