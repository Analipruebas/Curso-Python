"""
Sistema de Gestion de Citas Médicas.
"""

# ============== Clase Paciente ================


class Paciente:
    """Representa un paciente dentro del consultorio médico para llevar su registro e historial."""

    # Permite asignar un número consecutivo único a cada paciente sin repetir IDs
    contador_pacientes = 0

    def __init__(self, nombre, edad, telefono, email):
        """Crea un paciente nuevo y le asigna un ID automático.

        Args:
            nombre (str): Nombre completo del paciente.
            edad (int): Edad del paciente en años.
            telefono (str): Teléfono de contacto del paciente.
            email (str): Correo electrónico del paciente.
        """
        # Avanza el conteo global para que el próximo paciente obtenga el siguiente folio
        Paciente.contador_pacientes += 1

        # Crea un identificador legible y uniforme para ubicar al paciente en el consultorio
        self.id = f"PAC{Paciente.contador_pacientes:04d}"

        # Conserva los datos de contacto y demográficos del paciente
        self.nombre = nombre
        self.edad = edad
        self.telefono = telefono
        self.email = email

        # Guarda las citas asociadas al paciente para consultar su historial médico
        self.historial_citas = []

    def agregar_cita(self, cita):
        """Agrega una cita nueva al historial del paciente.

        Args:
            cita: Información o registro de la cita médica a guardar.
        """
        # Registra la cita en el historial personal del paciente para futuras consultas
        self.historial_citas.append(cita)

    def mostrar_info(self):
        """Muestra en consola los datos generales y el total de citas del paciente."""
        # Separa visualmente la ficha del paciente en consola
        print(f"\n{'='*50}")

        # Presenta los datos de identificación, contacto y volumen de visitas del paciente
        print(f"ID: {self.id} | Nombre: {self.nombre} | Edad: {self.edad} años")
        print(f"Teléfono: {self.telefono} | Email: {self.email}")
        print(f"Total de citas: {len(self.historial_citas)}")

        # Cierra el bloque visual de la ficha
        print(f"{'='*50}")

    def __str__(self):
        """Devuelve una representación en texto breve y legible del paciente.

        Returns:
            str: Cadena con el ID, nombre y edad del paciente.
        """
        # Permite imprimir o listar al paciente con un resumen rápido al usar print()
        return f"{self.id} - {self.nombre} ({self.edad} años)"


class Doctor:
    """
    Representa a un médico del consultorio con
    su información personal, especialidad y
    todas las citas que tiene programadas.

    Atributos de clase:
        contador_doctores (int): Lleva la cuenta del total de doctores registrados en el sistema.

    Atributos de instancia:
        id (str): Identificador único del doctor (ej: "DOC0001").
        nombre (str): Nombre completo del doctor.
        especialidad (str): Especialidad médica (ej: "Cardiología", "Pediatría").
        telefono (str): Número de teléfono de contacto.
        citas_programadas (list): Lista de objetos Cita asignados al doctor.
    """

    # Permite generar folios únicos consecutivos para cada médico registrado
    contador_doctores = 0

    def __init__(self, nombre, especialidad, telefono):
        """
        Constructor de la clase Doctor.

        Args:
            nombre (str): Nombre del doctor.
            especialidad (str): Especialidad médica.
            telefono (str): Teléfono de contacto.
        """
        # Lleva el total de médicos para asignar el siguiente número de registro
        Doctor.contador_doctores += 1

        # Genera el identificador del médico para agendar y buscar citas sin ambigüedad
        self.id = f"DOC{Doctor.contador_doctores:04d}"

        # Almacena los datos profesionales y de contacto del médico
        self.nombre = nombre
        self.especialidad = especialidad
        self.telefono = telefono

        # Mantiene la agenda del médico para revisar disponibilidad y citas asignadas
        self.citas_programadas = []

    def agregar_cita(self, cita):
        """
        Agrega una cita a la lista de citas programadas.

        Args:
            cita (Cita): Objeto de tipo Cita a agregar
        """
        # Incorpora la cita a la agenda del médico para bloquear ese horario o listar su consulta
        self.citas_programadas.append(cita)

    def verificar_disponibilidad(self, fecha, hora):
        """
        Verifica si el doctor está disponible en una fecha y hora.

        Args:
            fecha (str): Fecha a verificar
            hora (str): Hora a verificar

        Returns:
            bool: True si está disponible, False si no
        """
        # Revisa la agenda del médico para evitar empalmar dos consultas en el mismo turno
        for cita in self.citas_programadas:
            # Una cita cancelada ya no ocupa el horario, por eso solo bloquea si no está "Cancelada"
            if cita.fecha == fecha and cita.hora == hora and cita.estado != "Cancelada":
                return False

        # Indica que el horario está libre para agendar
        return True

    def mostrar_info(self):
        """Muestra toda la información del doctor y su cantidad de citas activas."""
        # Filtra únicamente las citas pendientes ("Programada") para reflejar su carga activa
        citas_activas = len([
            c for c in self.citas_programadas if c.estado == "Programada"
        ])

        # Enmarca la información del médico en consola
        print(f"\n{'=' * 50}")
        print(f"ID: {self.id} | Dr(a): {self.nombre}")
        print(f"Especialidad: {self.especialidad} | Teléfono: {self.telefono}")
        print(f"Citas programadas: {citas_activas}")
        print(f"{'=' * 50}")

    def __str__(self):
        """
        Retorna la representación en string del doctor.

        Returns:
            str: Representación del doctor
        """
        # Entrega una línea resumen cuando el objeto Doctor se imprime en listados
        return f"{self.id} - Dr(a). {self.nombre} - {self.especialidad}"


# ================== HERENCIA: ESPECIALIDADES ================

# ========================= SUBCLASES DE DOCTOR =========================


class Cardiologo(Doctor):
    """Representa a un médico especialista en cardiología."""

    def __init__(self, nombre, telefono):
        """Inicializa un cardiólogo con su tarifa de consulta fija.

        Args:
            nombre (str): Nombre completo del cardiólogo.
            telefono (str): Número de teléfono de contacto.
        """
        # Configura los atributos comunes de Doctor fijando la especialidad de Cardiología
        super().__init__(nombre, "Cardiología", telefono)

        # Define la tarifa propia de la especialidad para mostrarla en el detalle de la cita
        self.costo_consulta = 800


class Pediatra(Doctor):
    """Representa a un médico especialista en pediatría."""

    def __init__(self, nombre, telefono):
        """Inicializa un pediatra con su tarifa de consulta fija.

        Args:
            nombre (str): Nombre completo del pediatra.
            telefono (str): Número de teléfono de contacto.
        """
        # Configura los atributos comunes de Doctor fijando la especialidad de Pediatría
        super().__init__(nombre, "Pediatría", telefono)

        # Define la tarifa propia de Pediatría para el cobro o reporte de la consulta
        self.costo_consulta = 600


class Dermatologo(Doctor):
    """Representa a un médico especialista en dermatología."""

    def __init__(self, nombre, telefono):
        """Inicializa un dermatólogo con su tarifa de consulta fija.

        Args:
            nombre (str): Nombre completo del dermatólogo.
            telefono (str): Número de teléfono de contacto.
        """
        # Configura los atributos comunes de Doctor fijando la especialidad de Dermatología
        super().__init__(nombre, "Dermatología", telefono)

        # Define la tarifa propia de Dermatología para el detalle de la cita
        self.costo_consulta = 700


# ============================ CLASE CITA ============================


class Cita:
    """Representa una cita médica entre un paciente y un doctor."""

    # Genera folios consecutivos para identificar cada cita agendada
    contador_citas = 0

    def __init__(self, paciente, doctor, fecha, hora, motivo):
        """Inicializa una cita médica con estado programado y sin diagnóstico aún.

        Args:
            paciente (Paciente): Objeto paciente que solicita la cita.
            doctor (Doctor): Objeto doctor asignado a la consulta.
            fecha (str): Fecha de la cita (formato "DD/MM/YYYY").
            hora (str): Hora de la cita (formato "HH:MM").
            motivo (str): Motivo o síntoma principal de la consulta.
        """
        # Lleva el consecutivo de citas para asignar un folio único
        Cita.contador_citas += 1

        # Crea el ID de la cita para consultarla, cancelarla o completarla después
        self.id = f"CIT{Cita.contador_citas:04d}"

        # Vincula al paciente y al doctor con el horario y motivo de la atención
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha
        self.hora = hora
        self.motivo = motivo

        # Inicia la cita como pendiente y deja el diagnóstico vacío hasta atenderla
        self.estado = "Programada"
        self.diagnostico = ""

    def cancelar(self):
        """Cambia el estado de la cita a 'Cancelada'."""
        # Anula la cita para que deje de contar como activa y libere el horario del médico
        self.estado = "Cancelada"

    def completar(self, diagnostico):
        """
        Marca la cita como completada y guarda el diagnóstico médico.

        Args:
            diagnostico (str): Diagnóstico o indicaciones registradas tras la consulta.
        """
        # Cierra la consulta como atendida
        self.estado = "Completada"

        # Conserva el resultado médico de la consulta para consultarlo en el expediente de la cita
        self.diagnostico = diagnostico

    def mostrar_info(self):
        """Muestra toda la información detallada de la cita médica."""
        # Separa el detalle de la cita en consola
        print(f"\n{'='*60}")
        print(f"ID Cita: {self.id} | Estado: {self.estado}")
        print(f"Paciente: {self.paciente.nombre} | ID: {self.paciente.id}")
        print(f"Doctor: {self.doctor.nombre} - {self.doctor.especialidad}")
        print(f"Fecha: {self.fecha} | Hora: {self.hora}")
        print(f"Motivo: {self.motivo}")
        # Solo muestra el diagnóstico si la cita ya fue atendida y tiene texto registrado
        if self.diagnostico:
            print(f"Diagnostico: {self.diagnostico}")
        # Toma la tarifa del objeto doctor asignado a la cita
        print(f"Costo: ${self.doctor.costo_consulta}")
        print(f"{'='*60}")

    def __str__(self):
        """
        Retorna la representación en string de la cita médica.

        Returns:
            str: Resumen de la cita con ID, paciente, doctor, fecha, hora y estado.
        """
        # Resume los datos clave de la cita para listados rápidos en consola
        return (
            f"{self.id} - {self.paciente.nombre} con {self.doctor.nombre} "
            f"({self.fecha} {self.hora}) [{self.estado}]"
        )


# ======================== Clase consultorio ==================


class Consultorio:
    """
    Gestiona todo el sistema de citas médicas, pacientes y doctores.

    Atributos de instancia:
        nombre (str): Nombre del consultorio médico.
        pacientes (list): Lista de objetos Paciente registrados.
        doctores (list): Lista de objetos Doctor registrados.
        citas (list): Lista de objetos Cita agendadas en el sistema.
    """

    def __init__(self, nombre):
        """
        Inicializa el consultorio con sus listas vacías de registros.

        Args:
            nombre (str): Nombre del consultorio médico.
        """
        # Identifica al consultorio que administra los registros
        self.nombre = nombre

        # Centralizan los registros del consultorio para buscarlos, listarlos y validar citas
        self.pacientes = []
        self.doctores = []
        self.citas = []

    def registrar_paciente(self, nombre, edad, telefono, email):
        """
        Crea un nuevo paciente y lo agrega al registro del consultorio.

        Args:
            nombre (str): Nombre completo del paciente.
            edad (int): Edad del paciente en años.
            telefono (str): Teléfono de contacto.
            email (str): Correo electrónico del paciente.
        """
        # Crea el registro del paciente con su ID automático
        paciente = Paciente(nombre, edad, telefono, email)

        # Lo incorpora al padrón del consultorio para poder agendarle citas
        self.pacientes.append(paciente)

        # Informa al usuario el ID asignado para que pueda referenciarlo luego
        print(f"\n✓ Paciente registrado exitosamente con ID: {paciente.id}")

        # Devuelve el objeto por si el llamador necesita usarlo de inmediato
        return paciente

    def registra_doctor(self, tipo, nombre, telefono):
        """
        Registra un doctor según su especialidad y retorna la instancia creada.

        Args:
            tipo (str): Código de especialidad ("1" Cardiología, "2" Pediatría,
                "3" Dermatología).
            nombre (str): Nombre completo del doctor.
            telefono (str): Teléfono de contacto del doctor.

        Returns:
            Doctor | None: Instancia del doctor registrado o None si el tipo no es válido.
        """
        # Instancia la subclase correspondiente para asignar especialidad y tarifa correctas
        if tipo == "1":
            doctor = Cardiologo(nombre, telefono)
        elif tipo == "2":
            doctor = Pediatra(nombre, telefono)
        elif tipo == "3":
            doctor = Dermatologo(nombre, telefono)
        else:
            # Detiene el alta si se eligió una especialidad inexistente
            print("✗ Tipo de especialidad no válido")
            return None

        # Agrega al médico a la plantilla del consultorio para permitir asignarle citas
        self.doctores.append(doctor)

        # Confirma el alta mostrando el ID asignado
        print(f"\n✓ Doctor registrado exitosamente con ID: {doctor.id}")

        return doctor

    def agendar_cita(self, id_paciente, id_doctor, fecha, hora, motivo):
        """
        Valida datos y agenda una nueva cita médica entre un paciente y un doctor.

        Args:
            id_paciente (str): Identificador del paciente (por ejemplo, "PAC0001").
            id_doctor (str): Identificador del doctor (por ejemplo, "DOC0001").
            fecha (str): Fecha solicitada para la cita (formato "DD/MM/YYYY").
            hora (str): Hora solicitada para la cita (formato "HH:MM").
            motivo (str): Motivo de la consulta médica.

        Returns:
            Cita | None: Instancia de Cita creada si se agenda correctamente, o None
                si faltan registros o el doctor no tiene disponibilidad.
        """
        # Localiza ambos registros para validar que existan antes de crear la cita
        paciente = self.buscar_paciente(id_paciente)
        doctor = self.buscar_doctor(id_doctor)

        # Impide agendar si alguno de los IDs no corresponde a un registro válido
        if not paciente or not doctor:
            print("✗ Paciente o Doctor no encontrado")
            return None

        # Evita programar dos consultas a la misma hora con el mismo médico
        if not doctor.verificar_disponibilidad(fecha, hora):
            print("✗ El doctor no esta disponible en ese horario")
            return None

        # Crea la cita y la registra en los tres lugares para mantener sincronizados el consultorio, el paciente y el doctor
        cita = Cita(paciente, doctor, fecha, hora, motivo)
        self.citas.append(cita)
        paciente.agregar_cita(cita)
        doctor.agregar_cita(cita)

        print(f"\n✓ Cita agendada exitosamente con ID: {cita.id}")

        return cita

    def buscar_paciente(self, id_paciente):
        """
        Busca un paciente registrado en el consultorio por su identificador.

        Args:
            id_paciente (str): Identificador único del paciente (por ejemplo, "PAC0001").

        Returns:
            Paciente | None: El objeto Paciente encontrado o None si no existe.
        """
        # Localiza al paciente para consultar su ficha, agendarle citas o revisar su historial
        for paciente in self.pacientes:
            if paciente.id == id_paciente:
                return paciente

        # Señala que no existe un paciente con ese ID
        return None

    def buscar_doctor(self, id_doctor):
        """
        Busca un doctor registrado en el consultorio por su identificador.

        Args:
            id_doctor (str): Identificador único del doctor (por ejemplo, "DOC0001").

        Returns:
            Doctor | None: El objeto Doctor encontrado o None si no existe.
        """
        # Localiza al médico para ver su información o asignarlo a una cita
        for doctor in self.doctores:
            if doctor.id == id_doctor:
                return doctor

        # Señala que no existe un doctor con ese ID
        return None

    def buscar_cita(self, id_cita):
        """
        Busca una cita registrada en el consultorio por su identificador.

        Args:
            id_cita (str): Identificador único de la cita (por ejemplo, "CIT0001").

        Returns:
            Cita | None: El objeto Cita encontrado o None si no existe.
        """
        # Localiza una cita específica para ver su detalle, cancelarla o registrar diagnóstico
        for cita in self.citas:
            if cita.id == id_cita:
                return cita

        # Señala que no existe una cita con ese ID
        return None

    def mostrar_pacientes(self):
        """Muestra en consola la lista de todos los pacientes registrados."""
        # Evita imprimir un listado vacío si aún no hay altas de pacientes
        if not self.pacientes:
            print("✗ No hay pacientes registrados")
            return

        # Muestra el padrón completo para consultar IDs y nombres rápidamente
        print(f"\n{'='*60}\nLISTADO DE PACIENTES ({len(self.pacientes)} total)\n{'='*60}")
        for paciente in self.pacientes:
            print(paciente)

    def mostrar_doctores(self):
        """Muestra en consola la lista de todos los doctores registrados."""
        # Evita mostrar un listado vacío si no hay doctores en el sistema
        if not self.doctores:
            print("✗ No hay doctores registrados")
            return

        # Muestra el directorio médico para ubicar IDs y especialidades al agendar
        print(f"\n{'='*60}\nLISTADO DE DOCTORES ({len(self.doctores)} total)\n{'='*60}")
        for doctor in self.doctores:
            print(doctor)

    def mostrar_citas(self, filtro="todas"):
        """
        Muestra las citas registradas en el consultorio según un filtro de estado.

        Args:
            filtro (str, optional): Criterio de filtrado de citas ("todas",
                "programadas", "completadas" o "canceladas").
        """
        # Evita procesar listados cuando aún no se ha agendado ninguna cita
        if not self.citas:
            print("✗ No hay citas registradas")
            return

        # Normaliza a minúsculas y usa if/elif/else para aplicar exactamente un filtro
        estado_filtro = filtro.lower()
        if estado_filtro == "programadas":
            cita_filtradas = [c for c in self.citas if c.estado == "Programada"]
        elif estado_filtro == "completadas":
            cita_filtradas = [c for c in self.citas if c.estado == "Completada"]
        elif estado_filtro == "canceladas":
            cita_filtradas = [c for c in self.citas if c.estado == "Cancelada"]
        else:
            cita_filtradas = self.citas

        # Muestra el resultado filtrado junto con el total de citas que cumplen el criterio
        print(f"\n{'='*60}\nCITAS - {filtro.upper()} ({len(cita_filtradas)} total)\n{'='*60}")
        for cita in cita_filtradas:
            print(cita)


def mostrar_menu():
    """Muestra en consola el menú principal de opciones del sistema de citas."""
    # Presenta las operaciones disponibles para administrar el consultorio desde consola
    print("\n" + "=" * 60)
    print(f"{'🏥 SISTEMA DE GESTIÓN DE CITAS MÉDICAS':^60}")
    print("=" * 60)

    print("1.  Registrar nuevo paciente")
    print("2.  Registrar nuevo doctor")
    print("3.  Agendar cita")
    print("4.  Ver información de paciente")
    print("5.  Ver información de doctor")
    print("6.  Ver información de cita")
    print("7.  Cancelar cita")
    print("8.  Completar cita (agregar diagnóstico)")
    print("9.  Listar todos los pacientes")
    print("10. Listar todos los doctores")
    print("11. Listar todas las citas")
    print("12. Listar citas programadas")
    print("0.  Salir")
    print("=" * 60)


def main():
    """Ejecuta el bucle principal interactivo del sistema de gestión de citas."""
    # Crea la instancia central que contendrá todos los registros de la sesión
    consultorio = Consultorio("Centro Medico Salud Total")

    # Precarga un médico por especialidad para poder agendar citas de prueba de inmediato
    consultorio.registra_doctor("1", "Ana García", "555-0101")
    consultorio.registra_doctor("2", "Carlos Rodríguez", "555-0102")
    consultorio.registra_doctor("3", "María López", "555-0103")

    # Mantiene la aplicación activa hasta que el usuario seleccione salir
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opcion: ").strip()

        if opcion == "1":
            # Captura los datos básicos y da de alta a un paciente en el consultorio
            print("\n--- REGISTRAR NUEVO PACIENTE---")
            nombre = input("Nombre completo: ")
            edad = int(input("Edad: "))
            telefono = input("Teléfono: ")
            email = input("Email: ")
            consultorio.registrar_paciente(nombre, edad, telefono, email)

        elif opcion == "2":
            # Captura especialidad y datos para dar de alta a un nuevo médico
            print("\n --- REGISTRAR NUEVO DOCTOR ---")
            print("Especialidades: 1. Cardiología 2. Pediatría 3. Dermatología")
            tipo = input("Seleccione especialidad: ").strip()
            nombre = input("Nombre completo: ")
            telefono = input("Teléfono: ")
            consultorio.registra_doctor(tipo, nombre, telefono)

        elif opcion == "3":
            # Muestra catálogos de referencia y agenda una cita validando disponibilidad
            print("\n ---AGENDAR CITA---")
            consultorio.mostrar_pacientes()
            id_paciente = input("\n ID del paciente: ").strip().upper()
            consultorio.mostrar_doctores()
            id_doctor = input("\n ID del doctor: ").strip().upper()
            fecha = input("Fecha (YYYY-MM-DD): ").strip()
            hora = input("Hora (HH:MM): ").strip()
            motivo = input("Motivo de la consulta: ")
            consultorio.agendar_cita(id_paciente, id_doctor, fecha, hora, motivo)

        elif opcion == "4":
            # Consulta el expediente y total de citas de un paciente
            id_paciente = input("\n ID del paciente: ").strip().upper()
            paciente = consultorio.buscar_paciente(id_paciente)
            if paciente:
                paciente.mostrar_info()
            else:
                print("✗ Paciente no encontrado")

        elif opcion == "5":
            # Consulta los datos y citas activas de un doctor
            id_doctor = input("\n ID del doctor: ").strip().upper()
            doctor = consultorio.buscar_doctor(id_doctor)
            if doctor:
                doctor.mostrar_info()
            else:
                print("✗ Doctor no encontrado")

        elif opcion == "6":
            # Consulta el detalle completo de una cita, incluyendo diagnóstico si existe
            id_cita = input("\nID de la cita: ").strip().upper()
            cita = consultorio.buscar_cita(id_cita)
            if cita:
                cita.mostrar_info()
            else:
                print("✗ Cita no encontrada")

        elif opcion == "7":
            # Cancela una cita para liberar su horario y marcarla como inactiva
            id_cita = input("\nID de la cita a cancelar: ").strip().upper()
            cita = consultorio.buscar_cita(id_cita)
            if cita:
                cita.cancelar()
                print("\n✓ Cita cancelada exitosamente")
            else:
                print("✗ Cita no encontrada")

        elif opcion == "8":
            # Registra el diagnóstico y cierra la cita como completada
            id_cita = input("\nID de la cita: ").strip().upper()
            cita = consultorio.buscar_cita(id_cita)
            if cita:
                diagnostico = input("Diagnostico: ")
                cita.completar(diagnostico)
                print("\n✓ Cita completada exitosamente")
            else:
                print("✗ Cita no encontrada")

        elif opcion == "9":
            # Lista todos los pacientes registrados en el consultorio
            consultorio.mostrar_pacientes()

        elif opcion == "10":
            # Lista todos los doctores registrados en el consultorio
            consultorio.mostrar_doctores()

        elif opcion == "11":
            # Muestra el historial completo de citas sin importar su estado
            consultorio.mostrar_citas("todas")

        elif opcion == "12":
            # Muestra solo las citas pendientes de atención
            consultorio.mostrar_citas("programadas")

        elif opcion == "0":
            # Finaliza la sesión y cierra el programa
            print("\n¡Gracias por usar el Sistema de Gestión de Citas Médicas!")
            print("¡Hasta pronto! 👋\n")
            break

        else:
            # Avisa cuando se teclea una opción fuera del menú
            print("\n✗ Opción no válida. Por favor, intente de nuevo.")

        # Evita que el menú tape inmediatamente el resultado de la opción elegida
        input("\nPresione ENTER para continuar...")


# ===== EJECUTAR EL PROGRAMA =====
# Inicia el sistema solo cuando este archivo se ejecuta directamente
main()