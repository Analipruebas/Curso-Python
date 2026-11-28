# Define la clase AnalisisVentas para analizar una serie de ventas en una tupla
class AnalisisVentas:
    """
    Analiza una serie histórica de cifras de ventas almacenadas en una tupla.

    Atributos de instancia:
        datos_ventas (tuple[int | float, ...]): Serie ordenada de cifras de venta.
    """

    def __init__(self, datos_ventas):
        """
        Inicializa la clase con la tupla de datos de ventas.

        Args:
            datos_ventas (tuple[int | float, ...]): Cifras de ventas
                ordenadas históricamente.
        """
        # Almacena la tupla recibida como atributo de instancia
        self.datos_ventas = datos_ventas

    def venta_maxima(self):
        """
        Busca el índice y el valor de la cifra de venta más alta en la tupla.

        Returns:
            tuple[int, int | float] | None: Tupla con `(índice, valor_máximo)`,
                o `None` si `datos_ventas` está vacía.
        """
        # Evita error si la tupla no contiene elementos
        if not self.datos_ventas:
            return None

        # Obtiene el valor más alto y su primera posición en la tupla
        valor_maximo = max(self.datos_ventas)
        indice_maximo = self.datos_ventas.index(valor_maximo)
        return indice_maximo, valor_maximo

    def venta_minima(self):
        """
        Busca el índice y el valor de la cifra de venta más baja en la tupla.

        Returns:
            tuple[int, int | float] | None: Tupla con `(índice, valor_mínimo)`,
                o `None` si `datos_ventas` está vacía.
        """
        # Evita error si la tupla no contiene elementos
        if not self.datos_ventas:
            return None

        # Obtiene el valor más bajo y su primera posición en la tupla
        valor_minimo = min(self.datos_ventas)
        indice_minimo = self.datos_ventas.index(valor_minimo)
        return indice_minimo, valor_minimo

    def frecuencia_venta(self, venta):
        """
        Cuenta cuántas veces aparece una cifra de venta específica en la tupla.

        Args:
        venta (int | float): Cifra de venta a buscar en `datos_ventas`.

        Returns:
        int: Cantidad de veces que `venta` aparece en `datos_ventas`.
        """
         # Cuenta las apariciones exactas de la venta en la tupla
        conteo = self.datos_ventas.count(venta)
        return conteo


def main():
    """
    Ejecuta una prueba de los métodos de `AnalisisVentas`.

    Returns:
        None: Imprime los resultados del análisis de ventas en consola.
    """
    tupla = (100, 150, 150, 50, 250, 300, 100, 350, 200, 200, 150)
    analisis = AnalisisVentas(tupla)
    print(f"Ventas totales: {tupla}")

    idx_max, val_max = analisis.venta_maxima()
    idx_min, val_min = analisis.venta_minima()
    dato_venta = 200
    frecuencia = analisis.frecuencia_venta(dato_venta)

    print(f"La venta máxima tiene el índice {idx_max} y es {val_max}.")
    print(f"La venta mínima tiene el índice {idx_min} y es {val_min}.")
    print(f"Frecuencia de la venta por un valor de {dato_venta} es {frecuencia}.")



main()