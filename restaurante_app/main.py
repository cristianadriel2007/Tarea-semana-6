from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():
    """
    Punto de entrada del sistema.
    """

    restaurante = Restaurante()

    # Crear platillos
    ceviche = Platillo(
        "Ceviche de camarón",
        8.50,
        True,
        "Mariscos"
    )

    encebollado = Platillo(
        "Encebollado",
        5.75,
        True,
        "Sopa"
    )

    # Crear bebidas
    coca_cola = Bebida(
        "Coca-Cola",
        1.50,
        True,
        500
    )

    jugo_maracuya = Bebida(
        "Jugo de maracuyá",
        2.00,
        True,
        350
    )

    # Agregar productos
    restaurante.agregar_producto(ceviche)
    restaurante.agregar_producto(encebollado)
    restaurante.agregar_producto(coca_cola)
    restaurante.agregar_producto(jugo_maracuya)

    # Mostrar productos registrados
    restaurante.mostrar_productos()


if __name__ == "__main__":
    main()