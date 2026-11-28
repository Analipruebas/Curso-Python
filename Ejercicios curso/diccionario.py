# Define la clase GestionInventario para administrar existencias de una tienda
class GestionInventario:
    """
    Administra el inventario de productos de una tienda mediante un diccionario.

    Atributos de instancia:
        inventario (dict[str, int]): Mapea nombre de producto con su cantidad.
    """

    def __init__(self):
        """
        Inicializa el inventario como un diccionario vacío.

        Returns:
            None: Crea el atributo de instancia `inventario`.
        """
        # Diccionario vacío: clave = nombre del producto, valor = cantidad
        self.inventario = {}

    def añadir_producto(self, producto, cantidad):
        """
        Añade un producto nuevo o suma cantidad si el producto ya existe.

        Args:
            producto (str): Clave del producto.
            cantidad (int): Cantidad del producto a registrar o sumar.

        Returns:
            None: Actualiza `self.inventario` en su lugar.
        """
        # Si el producto ya existe, acumula la cantidad; si no, lo registra
        if producto in self.inventario:
            self.inventario[producto] += cantidad
        else:
            self.inventario[producto] = cantidad

    def eliminar_producto(self, producto):
        """
        Elimina un producto del inventario por su clave si existe.

        Args:
            producto (str): Nombre del producto a eliminar.

        Returns:
            None: Elimina la clave del diccionario o informa si no existe.
        """
        # Verifica existencia antes de usar .pop() para evitar KeyError
        if producto in self.inventario:
            self.inventario.pop(producto)
        else:
            print("No existe producto a eliminar.")

    def consultar_producto(self, producto):
        """
        Obtiene la cantidad de un producto específico o un mensaje si no existe.

        Args:
            producto (str): Nombre del producto a consultar.

        Returns:
            int | str: Cantidad disponible o `"Producto no existe en el inventario."`.
        """
        # Usa el valor por defecto de .get() cuando el producto no está en el diccionario
        mensaje_faltante = "Producto no existe en el inventario."
        cantidad_especifica = self.inventario.get(producto, mensaje_faltante)
        return cantidad_especifica

    def mostrar_inventario(self):
        """
        Imprime todos los productos del inventario y sus cantidades.

        Returns:
            None: Muestra el encabezado y cada par clave-valor en consola.
        """
        print("--- Inventario ---")
        # Recorre cada producto y su cantidad en el diccionario
        for producto, cantidad in self.inventario.items():
            print(f"{producto}: {cantidad}")
        print("---------------")


def main():
    """
    Ejecuta una prueba de los métodos de `GestionInventario`.

    Returns:
        None: Muestra el flujo de consulta, listado y eliminación en consola.
    """
    inventario = GestionInventario()
    inventario.añadir_producto("Manzanas", 10)
    inventario.añadir_producto("Peras", 5)
    inventario.añadir_producto("Manzanas", 5)

    consul = inventario.consultar_producto("Manzanas")
    print(f"Consultar Manzanas: {consul}")

    inventario.mostrar_inventario()

    inventario.eliminar_producto("Peras")

    print("Inventario después de eliminar Peras:")
    inventario.mostrar_inventario()


main()