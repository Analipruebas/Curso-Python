"""
Sistema de Pedidos de Restaurante con Delivery.
"""

# ===== BASE DE DATOS DEL RESTAURANTE =====

# Catálogo de platillos por categoría para mostrar opciones, calcular precios, estimar tiempos y asignar puntos
menu = {
    "entradas": {
        "Nachos": {"precio": 8.50, "tiempo": 10, "puntos": 50},
        "Alitas BBQ": {"precio": 12.00, "tiempo": 15, "puntos": 80},
        "Ensalada César": {"precio": 9.00, "tiempo": 8, "puntos": 60},
        "Croquetas": {"precio": 7.50, "tiempo": 12, "puntos": 45},
    },
    "principales": {
        "Pizza Margherita": {"precio": 15.00, "tiempo": 20, "puntos": 100},
        "Pizza Pepperoni": {"precio": 16.50, "tiempo": 20, "puntos": 110},
        "Hamburguesa Clásica": {"precio": 13.50, "tiempo": 18, "puntos": 90},
        "Hamburguesa BBQ": {"precio": 14.50, "tiempo": 18, "puntos": 95},
        "Pasta Carbonara": {"precio": 14.00, "tiempo": 15, "puntos": 95},
        "Pasta Bolognesa": {"precio": 13.00, "tiempo": 15, "puntos": 85},
    },
    "postres": {
        "Helado": {"precio": 5.00, "tiempo": 2, "puntos": 30},
        "Tarta de Queso": {"precio": 6.50, "tiempo": 3, "puntos": 40},
        "Brownie": {"precio": 5.50, "tiempo": 3, "puntos": 35},
        "Flan": {"precio": 4.50, "tiempo": 2, "puntos": 25},
    },
    "bebidas": {
        "Refresco": {"precio": 3.00, "tiempo": 1, "puntos": 15},
        "Agua": {"precio": 2.00, "tiempo": 1, "puntos": 10},
        "Jugo Natural": {"precio": 4.50, "tiempo": 3, "puntos": 25},
        "Café": {"precio": 2.50, "tiempo": 2, "puntos": 15},
    },
}

# Registro de clientes frecuentes para recuperar su saldo de puntos y reconocer su estatus VIP
clientes_vip = {
    "juan": {"puntos": 500, "pedidos": 12},
    "maria": {"puntos": 1200, "pedidos": 28},
    "pedro": {"puntos": 300, "pedidos": 7},
    "ana": {"puntos": 850, "pedidos": 19},
    "luis": {"puntos": 150, "pedidos": 3},
}

# Reglas promocionales para detectar combinaciones de platillos y aplicar descuentos automáticos
combos_del_dia = {
    "Combo Italiano": {
        "items": {"Pizza Margherita", "Refresco"},
        "descuento": 15,  # Porcentaje de descuento
    },
    "Combo Burger": {
        "items": {"Hamburguesa Clásica", "Nachos", "Refresco"},
        "descuento": 20,
    },
    "Combo Light": {
        "items": {"Ensalada César", "Agua", "Flan"},
        "descuento": 10,
    },
}

# ===== FUNCIONES DEL SISTEMA =====


def mostrar_bienvenidad():
    """Muestra el mensaje de bienvenida del restaurante."""
    # Enmarca el nombre del local para dar identidad visual al inicio de la atención
    print("=" * 60)
    print("=" * 15 + "🍕 ¡Bienvenido a Python Eats! 🍕")
    print("=" * 60)
    print()


def verificar_cliente():
    """
    Verifica si el cliente está registrado y retorna su información.

    Retorna:
        tuple: Tupla con (nombre_cliente, puntos_disponibles, es_vip).
    """
    # Guarda la respuesta para saber si se debe consultar o crear el perfil del cliente
    es_cliente = ""

    # Evita avanzar con una respuesta inválida o ambigua al identificar al cliente
    while es_cliente not in ["s", "n", "si", "no"]:
        es_cliente = input("¿Eres cliente registrado? (s/n): ").strip().lower()
        if es_cliente not in ["s", "n", "si", "no"]:
            print("❌ Por favor, ingresa 's' para si o 'n' para no.")

    if es_cliente in ["s", "si"]:
        # Sirve como clave para consultar puntos y pedidos previos en clientes_vip
        nombre = input("Ingresa tu nombre: ").strip()

        # Iguala mayúsculas y minúsculas para encontrar al cliente sin importar cómo escriba su nombre
        if nombre.lower() in clientes_vip:
            # Obtiene el saldo de puntos para permitir descuentos o canjes durante la compra
            puntos = clientes_vip[nombre.lower()]["puntos"]
            print(f"\n✨ ¡Hola {nombre}! Tienes {puntos} puntos acumulados.")
            print(f"📊 Has realizado {clientes_vip[nombre.lower()]['pedidos']} pedidos con nosotros.")
            return nombre, puntos, True
        else:
            print(f"\n👋 Hola {nombre}! No estás registrado como cliente VIP.")
            print("Te registraremos automáticamente después de tu pedido.")
            return nombre, 0, False

    else:
        print("\n👋 ¡Bienvenido nuevo cliente!")
        # Identifica al cliente en la sesión y permite registrarlo al cerrar su pedido
        nombre = input("¿Cómo te llamas? ").strip()
        print(f"    Gracias {nombre}, te registraremos después del pedido.")
        return nombre, 0, False


def mostrar_menu_principal():
    """Muestra el menú principal de opciones."""
    # Presenta las acciones disponibles para navegar entre consultar, comprar, canjear o salir
    print("\n" + "=" * 40)
    print("     MENÚ PRINCIPAL")
    print("=" * 40)
    print("1. 📖 Ver menú completo")
    print("2. 🛒 Realizar pedido")
    print("3. 🎁 Ver ofertas del día")
    print("4. ⭐ Canjear puntos")
    print("5. 🚪 Salir")
    print("=" * 40)


def mostrar_menu_completo():
    """Muestra todos los productos disponibles organizados por categoría."""
    print("\n" + "=" * 50)
    print("         MENÚ COMPLETO")
    print("=" * 50)

    # Agrupa los platillos por categoría para facilitar que el cliente encuentre lo que busca
    for categoria in menu:
        print(f"\n🍴 {categoria}")
        print("-" * 30)

        # Enumera cada platillo en pantalla para facilitar la lectura del catálogo
        contador = 1
        # Aísla los platillos de la categoría actual para listarlos bajo su sección
        productos = menu[categoria]

        for nombre in productos:
            # Extrae precio, tiempo y puntos para mostrar el valor de cada platillo al cliente
            info = productos[nombre]
            precio = info["precio"]
            tiempo = info["tiempo"]
            puntos = info["puntos"]
            print(f"{contador}. {nombre}")
            print(f"     💵 ${precio:.2f} | ⏱️ {tiempo} min | ⭐ {puntos} pts")
            contador += 1

    print("\n" + "=" * 50)
    # Pausa la pantalla para que el cliente alcance a leer el menú antes de regresar
    input("\nPresiona Enter para continuar...")


def mostrar_ofertas():
    """Muestra los combos especiales del día."""
    print("\n" + "=" * 50)
    print("       🎁 OFERTAS DEL DÍA 🎁")
    print("=" * 50)

    # Numera cada combo para presentar las promociones de forma ordenada
    contador = 1

    for nombre_combo in combos_del_dia:
        # Consulta qué platillos requiere cada combo y qué porcentaje descuenta
        info_combo = combos_del_dia[nombre_combo]
        # Arma un texto legible con los productos incluidos en la promoción
        productos = ""
        for item in info_combo["items"]:
            productos += f"{item}, "
        print(f"\n{contador}. {nombre_combo}")
        # Quita la coma y el espacio sobrantes al final de la lista de productos
        print(f"   Incluye: {productos[:-2]}")
        print(f"   💥 {info_combo['descuento']}% de descuento")
        contador += 1

    print("\n" + "=" * 50)
    input("\nPresiona Enter para continuar...")


def calcular_precio_con_puntos(total, puntos_disponibles):
    """
    Pregunta si el cliente quiere usar sus puntos y calcula el descuento.

    Argumentos:
        total (float): Total actual del pedido.
        puntos_disponibles (int): Puntos disponibles del cliente.

    Retorna:
        tuple: Tupla con (nuevo_total, puntos_usados).
    """
    # Evita ofrecer canje cuando el cliente no tiene puntos acumulados
    if puntos_disponibles == 0:
        return total, 0

    # Muestra el ahorro máximo posible para que el cliente decida si le conviene canjear
    descuento_maximo = puntos_disponibles / 100

    print(f"\n💰 Tienes {puntos_disponibles} puntos disponibles")
    print(f"   Equivalen a un descuento de hasta ${descuento_maximo:.2f}")

    # Registra si el cliente desea aplicar sus puntos como descuento en la orden
    usar = ""
    while usar not in ["s", "n", "si", "no"]:
        usar = input("¿Deseas usar tus puntos? (s/n): ").strip().lower()
        if usar not in ["s", "n", "si", "no"]:
            print("❌ Por favor, ingresa 's' o 'n'")

    if usar in ["s", "si"]:
        # Guarda cuántos puntos se canjearán una vez validado el monto
        puntos_a_usar = 0
        while True:
            entrada = input(f"¿Cuántos puntos quieres usar? (máx {puntos_disponibles}): ").strip()

            # Evita errores al convertir la entrada a entero si contiene letras o signos
            es_numero = True
            for char in entrada:
                if char not in "0123456789":
                    es_numero = False
                    break

            if es_numero and entrada != "":
                puntos_a_usar = int(entrada)
                if 0 <= puntos_a_usar <= puntos_disponibles:
                    # Convierte los puntos a dinero para descontarlos del total del pedido
                    descuento = puntos_a_usar / 100
                    # Impide que el descuento supere el total y deje un cobro negativo
                    if descuento <= total:
                        return total - descuento, puntos_a_usar
                    else:
                        print(f"❌ El descuento (${descuento:.2f}) es mayor que el total")
                else:
                    print(f"❌ Debes ingresar un número entre 0 y {puntos_disponibles}")
            else:
                print("❌ Por favor, ingresa un número válido")

    return total, 0


def verificar_combo(items_pedido):
    """
    Verifica si los ítems del pedido forman algún combo del día.

    Argumentos:
        items_pedido (list): Lista de nombres de productos incluidos en el pedido.

    Retorna:
        tuple: Tupla con (nombre_combo, descuento) o (None, 0) si no aplica ninguno.
    """
    for nombre_combo in combos_del_dia:
        info_combo = combos_del_dia[nombre_combo]

        # Comprueba si el pedido incluye todos los productos requeridos por el combo
        if all(item in items_pedido for item in info_combo["items"]):
            return nombre_combo, info_combo["descuento"]

    return None, 0


def realizar_pedido(nombre_cliente, puntos_disponibles):
    """
    Gestiona el armado del carrito y procesa el pedido final del cliente.

    Argumentos:
        nombre_cliente (str): Nombre del cliente.
        puntos_disponibles (int): Puntos disponibles del cliente.

    Retorna:
        tuple: Tupla con (total_final, puntos_ganados, puntos_usados).
    """
    # Acumula los platillos elegidos antes de calcular el total y confirmar la compra
    carrito = []

    # Mantiene abierto el submenú hasta que el cliente finalice su selección
    continuar = True

    while continuar:
        print("\n" + "=" * 40)
        print("       REALIZAR PEDIDO")
        print("=" * 40)
        print("1. Entradas")
        print("2. Platos Principales")
        print("3. Postres")
        print("4. Bebidas")
        print("5. Ver carrito")
        print("6. Finalizar pedido")
        print("=" * 40)

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "1":
            agregar_producto(carrito, "entradas")
        elif opcion == "2":
            agregar_producto(carrito, "principales")
        elif opcion == "3":
            agregar_producto(carrito, "postres")
        elif opcion == "4":
            agregar_producto(carrito, "bebidas")
        elif opcion == "5":
            mostrar_carrito(carrito)
        elif opcion == "6":
            # Impide enviar un pedido sin productos en el carrito
            if len(carrito) > 0:
                continuar = False
            else:
                print("\n❌ El carrito está vacío. Agrega productos antes de finalizar.")
        else:
            print("\n❌ Opción inválida. Intenta de nuevo.")

    # Calcula totales, descuentos, puntos y confirma la orden con lo acumulado en el carrito
    return procesar_pedido(carrito, nombre_cliente, puntos_disponibles)


def agregar_producto(carrito, categoria):
    """
    Agrega un producto al carrito desde una categoría específica del menú.

    Argumentos:
        carrito (list): Lista del carrito de compras a modificar.
        categoria (str): Clave de la categoría dentro del diccionario menu.
    """
    print(f"\n--- {categoria} ---")

    productos = menu[categoria]

    # Asocia el número que elige el usuario con el nombre y los datos del platillo
    lista_productos = []
    contador = 1

    for nombre in productos:
        info = productos[nombre]
        print(f"{contador}. {nombre} - ${info['precio']:.2f}")
        lista_productos += [(nombre, info)]
        contador += 1

    print("0. Volver")

    seleccion = input("\n¿Qué deseas agregar? (0 para volver): ").strip()

    # Evita que una entrada no numérica rompa la conversión a entero
    es_numero = True
    for char in seleccion:
        if char not in "0123456789":
            es_numero = False
            break

    if not es_numero or seleccion == "":
        print("❌ Por favor, ingresa un número válido.")
        return

    seleccion = int(seleccion)

    if seleccion == 0:
        return
    elif 1 <= seleccion <= len(lista_productos):
        # Recupera el platillo elegido para obtener su precio, tiempo y puntos
        nombre_producto, info_producto = lista_productos[seleccion - 1]

        cantidad_str = input("¿Cuántas unidades?: ").strip()

        # Valida que la cantidad sea un número entero positivo antes de agregar
        es_numero = True
        for char in cantidad_str:
            if char not in "0123456789":
                es_numero = False
                break

        if es_numero and cantidad_str != "" and int(cantidad_str) > 0:
            cantidad = int(cantidad_str)

            # Guarda una copia de los datos del platillo para calcular precios, tiempos y puntos después
            carrito += [
                (
                    nombre_producto,
                    cantidad,
                    info_producto["precio"],
                    info_producto["tiempo"],
                    info_producto["puntos"],
                )
            ]

            print(f"\n✅ {cantidad}x {nombre_producto} agregado al carrito")
        else:
            print("❌ Cantidad inválida.")
    else:
        print("❌ Selección inválida.")


def mostrar_carrito(carrito):
    """
    Muestra el contenido actual del carrito, subtotales, total y tiempo estimado.

    Argumentos:
        carrito (list): Lista de tuplas (nombre, cantidad, precio_unitario, tiempo_preparacion, puntos).
    """
    if len(carrito) == 0:
        print("\n🛒 El carrito está vacío.")
        input("\nPresiona Enter para continuar...")
        return

    print("\n" + "=" * 50)
    print("         🛒 TU CARRITO")
    print("=" * 50)

    # Suma el importe de cada producto para mostrar el total parcial del carrito
    total = 0
    # Estima el tiempo de preparación usando el platillo más lento (se preparan en paralelo)
    tiempo_total = 0

    for item in carrito:
        nombre, cantidad, precio, tiempo, puntos = item

        # Calcula el subtotal de este producto para mostrar cuánto aporta al total
        subtotal = cantidad * precio
        total += subtotal
        tiempo_total = max(tiempo_total, tiempo)

        print(f"{cantidad}x {nombre}")
        print(f"   ${precio:.2f} c/u = ${subtotal:.2f}")

    print("-" * 50)
    print(f"TOTAL: ${total:.2f}")
    print(f"Tiempo estimado: {tiempo_total} minutos")
    print("=" * 50)

    input("\nPresiona Enter para continuar...")


def procesar_pedido(carrito, nombre_cliente, puntos_disponibles):
    """
    Calcula subtotales, descuentos, puntos, solicita confirmación y registra el pedido.

    Argumentos:
        carrito (list): Lista de productos agregados al pedido.
        nombre_cliente (str): Nombre del cliente.
        puntos_disponibles (int): Puntos disponibles del cliente.

    Retorna:
        tuple: Tupla con (total_final, puntos_ganados, puntos_usados).
    """
    # Acumulan los datos del pedido para calcular cobros, tiempo de entrega y puntos
    subtotal = 0
    tiempo_max = 0
    puntos_ganados = 0
    items_pedido = []

    print("\n" + "=" * 60)
    print("         📋 RESUMEN DEL PEDIDO")
    print("=" * 60)

    for item in carrito:
        nombre, cantidad, precio, tiempo, puntos = item

        subtotal_item = cantidad * precio
        subtotal += subtotal_item
        puntos_ganados += puntos * cantidad
        tiempo_max = max(tiempo_max, tiempo)

        # Desglosa cada unidad para verificar si el pedido cumple con algún combo
        for _ in range(cantidad):
            items_pedido += [nombre]

        print(f"{cantidad}x {nombre}: ${subtotal_item:.2f}")

    print("-" * 60)
    print(f"Subtotal: ${subtotal:.2f}")

    # Aplica el descuento del combo si los productos coinciden con alguna oferta
    combo_aplicado, descuento_combo = verificar_combo(items_pedido)
    descuento_monto = 0

    if combo_aplicado:
        descuento_monto = subtotal * (descuento_combo / 100)
        print(f"\n🎉 ¡Combo {combo_aplicado} aplicado!")
        print(f"   Descuento del {descuento_combo}%: -${descuento_monto:.2f}")

    # Sirve como monto base para aplicar descuentos por puntos o promociones del día
    total = subtotal - descuento_monto

    # Registra cuántos puntos se descontaron para actualizar el saldo del cliente
    puntos_usados = 0

    if puntos_disponibles > 0:
        total, puntos_usados = calcular_precio_con_puntos(total, puntos_disponibles)
        if puntos_usados > 0:
            print(f"⭐ Puntos usados: {puntos_usados} (-${puntos_usados / 100:.2f})")

    # Simula el número consecutivo de pedido del día para activar promociones especiales
    pedidos_del_dia = 47

    # Otorga 10% extra de Happy Hour a los pedidos cuyo número termina en 7
    if pedidos_del_dia % 10 == 7:
        descuento_happy = total * 0.10
        print(f"\n🍻 ¡HAPPY HOUR! 10% descuento adicional: -${descuento_happy:.2f}")
        total -= descuento_happy

    # Bonifica el pedido número 50 como promoción especial del día
    if pedidos_del_dia == 50:
        print("\n🎊 ¡FELICIDADES! ¡Eres nuestro cliente #50 del día!")
        print("   ¡Tu pedido es GRATIS! 🎁")
        total = 0

    print("\n" + "=" * 60)
    print(f"TOTAL A PAGAR: ${total:.2f}")
    print(f"Tiempo de entrega: {tiempo_max} minutos")
    print(f"Puntos ganados: {puntos_ganados}")
    print("=" * 60)

    confirmar = ""
    while confirmar not in ["s", "n", "si", "no"]:
        confirmar = input("\n¿Confirmar pedido? (s/n): ").strip().lower()
        if confirmar not in ["s", "n", "si", "no"]:
            print("❌ Por favor, ingresa 's' o 'n'")

    if confirmar in ["s", "si"]:
        print("\n✅ ¡Pedido confirmado!")
        print(f"📍 Tu pedido llegará en {tiempo_max} minutos.")

        # Recoge la calificación del cliente al cerrar una orden confirmada
        print("\n⭐ ¿Cómo calificarías tu experiencia? (1-5 estrellas)")
        calificacion = input("Calificación: ").strip()

        if calificacion in ["1", "2", "3", "4", "5"]:
            # Muestra visualmente las estrellas elegidas por el cliente
            estrellas = "⭐" * int(calificacion)
            print(f"\n¡Gracias por tu calificación de {estrellas}!")

        # Registra al nuevo cliente como VIP para que acumule puntos en futuros pedidos
        if nombre_cliente.lower() not in clientes_vip:
            clientes_vip[nombre_cliente.lower()] = {"puntos": puntos_ganados, "pedidos": 1}
            print("\n¡Has sido registrado como cliente VIP, accede con tu nombre!")

        return total, puntos_ganados, puntos_usados
    else:
        print("\n❌ Pedido cancelado.")
        return 0, 0, 0


def menu_canjear_puntos(puntos_disponibles):
    """
    Muestra el menú para canjear puntos acumulados por productos del menú.

    Argumentos:
        puntos_disponibles (int): Puntos disponibles del cliente.

    Retorna:
        int: Cantidad de puntos utilizados en el canje.
    """
    # Bloquea el canje si el cliente no alcanza el mínimo de 100 puntos
    if puntos_disponibles < 100:
        print("\n❌ Necesitas al menos 100 puntos para canjear.")
        print(f"   Actualmente tienes: {puntos_disponibles} puntos")
        input("\nPresiona Enter para continuar...")
        return 0

    print("\n" + "=" * 50)
    print("       ⭐ CANJEAR PUNTOS ⭐")
    print("=" * 50)
    print(f"Puntos disponibles: {puntos_disponibles}")
    print("\nProductos disponibles para canje:")
    print("-" * 50)

    # Guarda únicamente los productos que el cliente puede canjear con su saldo actual
    productos_canjeables = []

    for categoria in menu:
        productos = menu[categoria]
        for nombre in productos:
            info = productos[nombre]
            # Calcula el costo en puntos del canje (3 veces los puntos base del platillo)
            puntos_necesarios = info["puntos"] * 3
            if puntos_necesarios <= puntos_disponibles:
                productos_canjeables += [(nombre, puntos_necesarios, categoria)]

    if len(productos_canjeables) == 0:
        print("No hay productos disponibles con tus puntos actuales.")
        input("\nPresiona Enter para continuar...")
        return 0

    for i, (nombre, puntos, categoria) in enumerate(productos_canjeables, 1):
        print(f"{i}. {nombre} ({categoria}) - {puntos} puntos")
    print("0. Volver")

    seleccion = input("\n¿Qué deseas canjear? ").strip()

    # Evita errores al convertir la opción elegida a número
    es_numero = True
    for char in seleccion:
        if char not in "0123456789":
            es_numero = False
            break

    if not es_numero or seleccion == "":
        print("❌ Selección inválida.")
        return 0

    seleccion = int(seleccion)

    if seleccion == 0:
        return 0
    elif 1 <= seleccion <= len(productos_canjeables):
        nombre, puntos_canje, categoria = productos_canjeables[seleccion - 1]
        print(f"\n✅ Has canjeado: {nombre}")
        print(f"   Puntos utilizados: {puntos_canje}")
        print(f"   ¡Tu pedido llegará en {menu[categoria][nombre]['tiempo']} minutos!")
        input("\nPresiona Enter para continuar...")
        return puntos_canje
    else:
        print("❌ Selección inválida.")
        return 0


def main():
    """Función principal que coordina el flujo general del sistema de pedidos."""
    # Saluda al usuario al iniciar la aplicación
    mostrar_bienvenidad()

    # Obtiene el perfil y saldo inicial del cliente para toda la sesión
    nombre_cliente, puntos_disponibles, es_vip = verificar_cliente()

    # Controlan la continuidad del menú y el saldo de puntos durante la sesión
    ejecutando = True
    puntos_totales_ganados = 0
    puntos_totales_usados = 0

    while ejecutando:
        mostrar_menu_principal()
        opcion = input("\nElige una opción: ").strip()

        if opcion == "1":
            mostrar_menu_completo()

        elif opcion == "2":
            # Actualiza el saldo disponible con lo ganado y usado en operaciones previas de la sesión
            saldo_actual = puntos_disponibles - puntos_totales_usados + puntos_totales_ganados
            total, puntos_ganados, puntos_usados = realizar_pedido(nombre_cliente, saldo_actual)
            puntos_totales_ganados += puntos_ganados
            puntos_totales_usados += puntos_usados
            # Habilita el canje de puntos en la misma sesión si el cliente completó un pedido
            if total > 0 or puntos_ganados > 0:
                es_vip = True

        elif opcion == "3":
            # Permite consultar las ofertas del día sin necesidad de iniciar un pedido
            mostrar_ofertas()

        elif opcion == "4":
            # Restringe el canje a clientes VIP para proteger el programa de puntos
            if es_vip:
                puntos_actual = puntos_disponibles - puntos_totales_usados + puntos_totales_ganados
                puntos_canjeados = menu_canjear_puntos(puntos_actual)
                puntos_totales_usados += puntos_canjeados
            else:
                print("\n❌ Necesitas ser cliente VIP para canjear puntos.")
                print("   Realiza tu primer pedido para registrarte.")
                input("\nPresiona Enter para continuar...")

        elif opcion == "5":
            print("\n" + "=" * 50)
            print("¡Gracias por visitarnos! 👋")
            print(f"Hasta pronto, {nombre_cliente}!")

            # Muestra el resumen de puntos solo si hubo movimientos durante la sesión
            if puntos_totales_ganados > 0 or puntos_totales_usados > 0:
                print("\nResumen de tu sesión:")
                print(f"  Puntos ganados: {puntos_totales_ganados}")
                print(f"  Puntos usados: {puntos_totales_usados}")
                saldo_final = puntos_disponibles - puntos_totales_usados + puntos_totales_ganados
                print(f"  Saldo de puntos: {saldo_final}")

            print("=" * 50)
            # Cierra el ciclo principal para terminar la ejecución
            ejecutando = False

        else:
            print("\n❌ Opción inválida. Por favor, elige entre 1 y 5.")

    print("\n¡Programa finalizado!")


# ===== EJECUTAR EL PROGRAMA =====
# Inicia el sistema solo cuando este archivo se ejecuta directamente
main()