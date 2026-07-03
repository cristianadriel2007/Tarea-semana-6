class Restaurante:
    """
    Administra los productos registrados en el restaurante.
    """

    def __init__(self):
        """
        Inicializa una lista vacía de productos.
        """
        self.productos = []

    def agregar_producto(self, producto):
        """
        Agrega un producto al restaurante.

        Args:
            producto: Objeto de tipo Producto, Platillo o Bebida.
        """
        self.productos.append(producto)
        print(f"\n'{producto.nombre}' fue agregado correctamente.")

    def mostrar_productos(self):
        """
        Muestra todos los productos registrados.

        Demuestra el concepto de polimorfismo al ejecutar el
        método mostrar_informacion() según el tipo de objeto.
        """
        print("\n========== PRODUCTOS REGISTRADOS ==========")

        if not self.productos:
            print("No existen productos registrados.")
            return

        for producto in self.productos:
            producto.mostrar_informacion()