# Define la clase GestionAsistencia para administrar asistencia con conjuntos
class GestionAsistencia:
    """
    Administra la asistencia de estudiantes a las actividades universitarias A y B.

    Atributos de instancia:
        asistentes_actividad_A (set[str]): Nombres de estudiantes de la actividad A.
        asistentes_actividad_B (set[str]): Nombres de estudiantes de la actividad B.
    """

    def __init__(self):
        """
        Inicializa dos conjuntos vacíos para registrar asistentes de A y B.

        Returns:
            None: Crea los atributos `asistentes_actividad_A` y `asistentes_actividad_B`.
        """
        # Inicializa conjuntos vacíos tipo set para evitar nombres duplicados
        self.asistentes_actividad_A = set()
        self.asistentes_actividad_B = set()

    def añadir_asistente(self, actividad, estudiante):
        """
        Registra un estudiante en el conjunto de la actividad indicada ('A' o 'B').

        Args:
            actividad (str): Actividad a la que pertenece el estudiante ('A' o 'B').
            estudiante (str): Nombre del estudiante a agregar.

        Returns:
            None: Actualiza el conjunto correspondiente en su lugar.
        """
        # Valida la actividad y agrega el estudiante al set correspondiente
        if actividad == "A":
            self.asistentes_actividad_A.add(estudiante)
        elif actividad == "B":
            self.asistentes_actividad_B.add(estudiante)
        else:
            print("No pertenece a ninguna actividad válida ('A' o 'B').")

    def asistencia_total(self):
        """
        Combina los asistentes de ambas actividades sin duplicados.

        Returns:
            set[str]: Unión de los conjuntos de actividad A y actividad B.
        """
        # Une ambos sets para obtener quienes asistieron al menos a una actividad
        conjunto_resultante = self.asistentes_actividad_A.union(
            self.asistentes_actividad_B
        )
        return conjunto_resultante

    def asistencia_comun(self):
        """
        Encuentra los estudiantes que asistieron a ambas actividades.

        Returns:
            set[str]: Intersección de los conjuntos de actividad A y actividad B.
        """
        # Obtiene los nombres presentes en ambos conjuntos
        interseccion_ambas = self.asistentes_actividad_A.intersection(
            self.asistentes_actividad_B
        )
        return interseccion_ambas

    def diferencia_actividad_A(self):
        """
        Encuentra los estudiantes que asistieron exclusivamente a la actividad A.

        Returns:
            set[str]: Estudiantes en la actividad A que no asistieron a la B.
        """
        # Filtra los asistentes de A que no aparecen en B
        diferencia_a = self.asistentes_actividad_A.difference(
            self.asistentes_actividad_B
        )
        return diferencia_a

    def diferencia_actividad_B(self):
        """
        Encuentra los estudiantes que asistieron exclusivamente a la actividad B.

        Returns:
            set[str]: Estudiantes en la actividad B que no asistieron a la A.
        """
        # Filtra los asistentes de B que no aparecen en A
        diferencia_b = self.asistentes_actividad_B.difference(
            self.asistentes_actividad_A
        )
        return diferencia_b


def main():
    """
    Ejecuta una prueba de los métodos de `GestionAsistencia`.

    Returns:
        None: Muestra los conjuntos resultantes en consola.
    """
    gestion = GestionAsistencia()
    gestion.añadir_asistente("A", "Ana")
    gestion.añadir_asistente("A", "Juan")
    gestion.añadir_asistente("B", "Luis")
    gestion.añadir_asistente("B", "Ana")

    print("Asistentes actividad A:", gestion.asistentes_actividad_A)
    print("Asistentes actividad B:", gestion.asistentes_actividad_B)
    print("Asistencia total:", gestion.asistencia_total())
    print("Asistencia común:", gestion.asistencia_comun())
    print("Diferencia actividad A:", gestion.diferencia_actividad_A())
    print("Diferencia actividad B:", gestion.diferencia_actividad_B())


main()