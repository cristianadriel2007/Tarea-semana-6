class Producto:
    """
    Representa un producto general del sistema del restaurante.

    Esta clase actúa como clase padre para demostrar el concepto
    de herencia en Programación Orientada a Objetos.
    """

    def __init__(self, nombre, precio, disponible):
        """
        Inicializa un nuevo producto.

        Args:
            nombre (str): Nombre del producto.
            precio (float): Precio del producto.
            disponible (bool): Indica si el producto está disponible.
        """
        self.nombre = nombre
        self.__precio = precio
        self.disponible = disponible

    def obtener_precio(self):
        """
        Devuelve el precio del producto.

        Returns:
            float: Precio del producto.
        """
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        """
        Actualiza el precio del producto.

        Args:
            nuevo_precio (float): Nuevo precio del producto.
        """
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print("Error: El precio debe ser mayor que cero.")

    def mostrar_informacion(self):
        """
        Muestra la información del producto.

        Este método será sobrescrito por las clases hijas.
        """
        print("\n=== PRODUCTO ===")
        print(f"Nombre       : {self.nombre}")
        print(f"Precio       : ${self.__precio:.2f}")
        print(f"Disponible   : {self.disponible}")