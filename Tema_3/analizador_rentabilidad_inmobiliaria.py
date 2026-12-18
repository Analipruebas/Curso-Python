# ============================================
# ANALIZADOR DE RENTABILIDAD INMOBILIARIA
# ============================================

# Diccionario con las tasas de ITP (Impuesto de Transmisiones Patrimoniales) en porcentaje
tasas_itp = {
    "Baja california": 2.0,
    "Aguascalientes": 2.4,
    "Ciudad de México": 9.0,
    "Estado de México": 3.25,
    "Jalisco": 4.0,
    "Campeche": 2.0,
    "Oaxaca": 2.0,
    "Nuevo León": 3.0,
    "Guerrero": 2.0,
    "Sinaloa": 2.0,
}


def crear_propiedad(direccion, precio, metros, habitaciones, comunidad_autonoma, tipo_inmueble):
    """
    Crea un diccionario con toda la información de una propiedad.

    Parámetros:
        direccion (str): Dirección o ubicación del inmueble.
        precio (float): Precio de compra de la propiedad.
        metros (float): Superficie en metros cuadrados.
        habitaciones (int): Número de habitaciones.
        comunidad_autonoma (str): Región o comunidad seleccionada para consultar el ITP.
        tipo_inmueble (str): Tipo de inmueble (por ejemplo, "Urbano" o "Rústico").

    Retorna:
        dict: Diccionario con los datos de la propiedad y su precio por metro cuadrado.
    """
    # Calcula el valor unitario por metro cuadrado dividiendo el precio total entre la superficie
    precio_por_m2 = precio / metros

    # Agrupa los atributos de entrada y el precio unitario calculado en un solo diccionario
    propiedad = {
        "direccion": direccion,
        "precio_compra": precio,
        "metros_cuadrados": metros,
        "habitaciones": habitaciones,
        "comunidad_autonoma": comunidad_autonoma,
        "tipo_inmueble": tipo_inmueble,
        "precio_por_m2": precio_por_m2,
    }
    return propiedad


def crear_financiamiento(entrada_porcentaje, tasa_anual, plazo_años, precio_total):
    """
    Crea un diccionario con la información y cuota mensual del financiamiento.

    Parámetros:
        entrada_porcentaje (float): Porcentaje del precio pagado como entrada inicial.
        tasa_anual (float): Tasa de interés anual en porcentaje.
        plazo_años (int): Duración del préstamo en años.
        precio_total (float): Precio total de compra de la propiedad.

    Retorna:
        dict: Diccionario con montos, cuota mensual y total a pagar del préstamo.
    """
    # Calcula el desembolso inicial de entrada aplicando el porcentaje al precio total
    entrada_monto = precio_total * (entrada_porcentaje / 100)

    # Capital principal que queda pendiente de financiar mediante préstamo
    monto_financiado = precio_total - entrada_monto

    # Convierte la tasa anual porcentual a tasa periódica mensual en forma decimal
    tasa_mensual = (tasa_anual / 100) / 12

    # Total de cuotas mensuales del préstamo (años * 12 meses)
    num_pagos = plazo_años * 12

    # Fórmula francesa de cuota fija: corregido de '-' a '*' para multiplicar el capital por el factor
    cuota_mensual = (
        monto_financiado
        * (tasa_mensual * ((1 + tasa_mensual) ** num_pagos))
        / (((1 + tasa_mensual) ** num_pagos) - 1)
    )

    # Costo total acumulado de todas las cuotas a lo largo del plazo
    total_a_pagar = cuota_mensual * num_pagos

    # Diccionario con el desglose financiero del préstamo
    financiamiento = {
        "entrada_porcentaje": entrada_porcentaje,
        "entrada_monto": entrada_monto,
        "monto_financiado": monto_financiado,
        "tasa_anual": tasa_anual,
        "plazo_años": plazo_años,
        "cuota_mensual": cuota_mensual,
        "total_a_pagar": total_a_pagar,
    }

    return financiamiento


def calcular_ibi(precio_compra, tipo_inmueble):
    """
    Calcula el IBI anual de forma estimada según el tipo de inmueble.

    Parámetros:
        precio_compra (float): Precio de compra de la vivienda.
        tipo_inmueble (str): Tipo de inmueble ("Urbano" o "Rústico").

    Retorna:
        float: IBI anual estimado.
    """
    # Selecciona el coeficiente según el tipo de inmueble evaluando comparaciones booleanas (1 o 0)
    tasa_ibi = 0.00428 * (tipo_inmueble == "Urbano") + 0.00567 * (tipo_inmueble == "Rústico")

    # Estima el valor catastral como el 70% del precio de compra
    valor_catastral = precio_compra * 0.70

    # Aplica la tasa estimada sobre el valor catastral para obtener el importe anual
    ibi_anual = valor_catastral * tasa_ibi

    return ibi_anual


def calcular_total_lista(lista_gastos):
    """
    Suma los montos de los tres primeros gastos de una lista de tuplas.

    Parámetros:
        lista_gastos (list): Lista de tuplas con formato (concepto, monto).

    Retorna:
        float: Total sumado de los gastos.
    """
    # Inicializa el acumulador en cero
    total = 0

    # Suma el segundo elemento ([1], el monto numérico) de cada una de las tres primeras tuplas
    total += lista_gastos[0][1]  # Primer gasto mensual
    total += lista_gastos[1][1]  # Segundo gasto mensual
    total += lista_gastos[2][1]  # Tercer gasto mensual

    return total


def crear_ingresos_alquiler(renta_mensual, meses_ocupados):
    """
    Crea un diccionario con la proyección de ingresos por alquiler.

    Parámetros:
        renta_mensual (float): Renta esperada por mes.
        meses_ocupados (int): Cantidad de meses al año en que estará alquilada (0 a 12).

    Retorna:
        dict: Diccionario con renta mensual, meses ocupados, ingreso anual y tasa de ocupación.
    """
    # Calcula el ingreso bruto anual multiplicando la renta mensual por los meses ocupados
    ingreso_anual = renta_mensual * meses_ocupados

    # Expresa los meses ocupados como porcentaje de un año de 12 meses
    tasa_ocupacion = (meses_ocupados / 12) * 100

    # Diccionario con la proyección de ingresos y ocupación
    ingresos = {
        "renta_mensual": renta_mensual,
        "meses_ocupados": meses_ocupados,
        "ingreso_anual": ingreso_anual,
        "tasa_ocupacion": tasa_ocupacion,
    }

    return ingresos


def calcular_gastos_compra_iniciales(precio, comunidad_autonoma):
    """
    Calcula los gastos iniciales asociados a la compra según la comunidad autónoma.

    Parámetros:
        precio (float): Precio de compra de la propiedad.
        comunidad_autonoma (str): Clave de la comunidad en tasas_itp.

    Retorna:
        tuple: Tupla con (impuesto_itp, notaria_registro, total).
    """
    # Obtiene el porcentaje de impuesto correspondiente a la clave indicada en tasas_itp
    tasa = tasas_itp[comunidad_autonoma]

    # Calcula el importe del impuesto aplicando la tasa porcentual sobre el precio de compra
    impuesto = precio * (tasa / 100)

    # Estima los gastos de notaría y registro como el 1.5% del precio de compra
    notaria = precio * 0.015

    # Suma impuesto y gastos notariales/registrales para obtener el total inicial de compra
    total = impuesto + notaria

    return (impuesto, notaria, total)


def calcular_metricas_rentabilidad(
    ingresos_anuales,
    gastos_anuales_operativos,
    gastos_anuales_totales,
    precio_propiedad,
    inversion_inicial,
):
    """
    Calcula indicadores clave de rentabilidad y retorno de la inversión.

    Parámetros:
        ingresos_anuales (float): Ingresos totales por alquiler en un año.
        gastos_anuales_operativos (float): Gastos operativos anuales sin contar la hipoteca.
        gastos_anuales_totales (float): Gastos anuales totales (incluyendo hipoteca).
        precio_propiedad (float): Precio de compra del inmueble.
        inversion_inicial (float): Desembolso inicial total (entrada más gastos de compra).

    Retorna:
        tuple: Tupla con (rentabilidad_bruta, rentabilidad_neta, cap_rate, roi_años).
    """
    # Rentabilidad bruta anual como porcentaje del precio de compra
    rentabilidad_bruta = (ingresos_anuales / precio_propiedad) * 100

    # Beneficio neto anual restando todos los gastos (operativos y financiación)
    beneficio_neto = ingresos_anuales - gastos_anuales_totales

    # Rentabilidad neta sobre el capital inicial desembolsado
    rentabilidad_neta = (beneficio_neto / inversion_inicial) * 100

    # NOI (Net Operating Income): ingresos anuales menos gastos operativos sin incluir la hipoteca
    noi = ingresos_anuales - gastos_anuales_operativos

    # Cap Rate: rendimiento operativo anual respecto al precio de compra
    cap_rate = (noi / precio_propiedad) * 100

    # Años teóricos para recuperar la inversión inicial; evita división entre cero con inf
    roi = inversion_inicial / beneficio_neto if beneficio_neto != 0 else float("inf")

    return (rentabilidad_bruta, rentabilidad_neta, cap_rate, roi)


def calcular_flujo_caja(ingresos_dict, gastos_mensuales_lista, cuota_hipoteca):
    """
    Calcula el flujo de caja mensual y anual de la inversión.

    Parámetros:
        ingresos_dict (dict): Diccionario con la información de ingresos por alquiler.
        gastos_mensuales_lista (list): Lista de tuplas con los gastos mensuales.
        cuota_hipoteca (float): Cuota mensual del préstamo hipotecario.

    Retorna:
        tuple: Tupla con (flujo_mensual, flujo_anual).
    """
    # Lee la renta mensual proyectada desde el diccionario de ingresos
    renta = ingresos_dict["renta_mensual"]

    # Calcula la suma de los gastos fijos mensuales
    gastos_mes = calcular_total_lista(gastos_mensuales_lista)

    # Flujo de caja mensual: renta esperada menos cuota hipotecaria y gastos mensuales
    flujo_mensual = renta - cuota_hipoteca - gastos_mes

    # Proyecta el flujo mensual a 12 meses
    flujo_anual = flujo_mensual * 12

    return (flujo_mensual, flujo_anual)


def evaluar_inversion(rentabilidad_neta, cap_rate, flujo_mensual):
    """
    Evalúa la inversión con un puntaje de 0 a 100, recomendación y semáforo.

    Parámetros:
        rentabilidad_neta (float): Porcentaje de rentabilidad neta calculado.
        cap_rate (float): Porcentaje de CAP Rate calculado.
        flujo_mensual (float): Flujo de caja mensual en dinero.

    Retorna:
        tuple: Tupla con (puntuacion, recomendacion, semaforo).
    """
    # Acumula puntos si se cumplen los umbrales de rentabilidad neta, CAP Rate y flujo positivo
    puntuacion = 0
    puntuacion += 40 * (rentabilidad_neta >= 6)
    puntuacion += 30 * (cap_rate >= 5)
    puntuacion += 30 * (flujo_mensual > 0)

    # Selecciona la etiqueta de recomendación según el puntaje total (de 0 a 100)
    recomendacion = (
        "Excelente Inversión" * (puntuacion >= 80)
        + "Buena Inversion" * (60 <= puntuacion < 80)
        + "Inversion Moderada" * (40 <= puntuacion < 60)
        + "Inversion Arriesgada" * (puntuacion < 40)
    )

    # Selecciona el ícono de semáforo correspondiente al rango de puntuación
    semaforo = (
        "🟢" * (puntuacion >= 70)
        + "🟡" * (40 <= puntuacion < 70)
        + "🔴" * (puntuacion < 40)
    )

    return (puntuacion, recomendacion, semaforo)


def solicitar_datos_propiedad():
    """
    Solicita al usuario por consola todos los datos de la propiedad, financiamiento y gastos.

    Retorna:
        dict: Diccionario completo con toda la información recopilada y calculada.
    """
    print("\n" + "=" * 60)
    print("🏠 DATOS DE LA PROPIEDAD")
    print("=" * 60)

    # Captura los atributos básicos del inmueble desde la consola
    direccion = input("\n📍 Dirección: ")
    precio = float(input("💰 Precio de compra ($): "))
    metros = float(input("📏 Metros cuadrados: "))
    habitaciones = int(input("🛏️  Número de habitaciones: "))
    tipo_inmueble = input("🏘️  Tipo de inmueble (Urbano/Rústico): ")

    # Convierte las claves de tasas_itp a lista para mostrar ejemplos de regiones disponibles
    print("\n🗺️  COMUNIDADES AUTÓNOMAS:")
    comunidades_list = list(tasas_itp)

    print(f"   {comunidades_list[0]}, {comunidades_list[1]}, {comunidades_list[2]}")
    print(f"   {comunidades_list[3]}, {comunidades_list[4]}, {comunidades_list[5]}")
    print(f"   {comunidades_list[6]}, {comunidades_list[7]}, {comunidades_list[8]}")
    print("   (y más...)")

    comunidad = input("\n🏛️  Comunidad Autónoma: ")

    # Crea el diccionario de la propiedad con los datos ingresados
    propiedad = crear_propiedad(direccion, precio, metros, habitaciones, comunidad, tipo_inmueble)

    print("\n" + "=" * 60)
    print("💳 FINANCIAMIENTO")
    print("=" * 60)

    # Captura los parámetros del préstamo hipotecario y calcula el plan de pagos
    entrada_pct = float(input("\n💵 Porcentaje de entrada (%): "))
    tasa = float(input("📈 Tasa de interés anual (%): "))
    plazo = int(input("📅 Plazo en años: "))

    financiamiento = crear_financiamiento(entrada_pct, tasa, plazo, precio)

    print("\n" + "=" * 60)
    print("🏦 INGRESOS ESPERADOS")
    print("=" * 60)

    # Captura la renta mensual esperada y la ocupación anual estimada
    renta = float(input("\n💸 Renta mensual estimada ($): "))
    meses_ocup = int(input("📆 Meses ocupados al año (10-12): "))

    ingresos = crear_ingresos_alquiler(renta, meses_ocup)

    print("\n" + "=" * 60)
    print("💸 GASTOS MENSUALES")
    print("=" * 60)

    # Solicita los gastos recurrentes mensuales y los guarda como lista de tuplas (concepto, monto)
    comunidad_gasto = float(input("\n🏢 Gastos de comunidad ($): "))
    seguro = float(input("🛡️  Seguro (mensual) ($): "))
    mantenimiento = float(input("🔧 Mantenimiento (mensual) ($): "))

    gastos_mes = [
        ("Gastos de comunidad", comunidad_gasto),
        ("Seguro", seguro),
        ("Mantenimiento", mantenimiento),
    ]

    print("\n" + "=" * 60)
    print("💸 GASTOS ANUALES EXTRAS")
    print("=" * 60)

    # Calcula el IBI anual de forma automática a partir del precio y el tipo de inmueble
    ibi = calcular_ibi(precio, tipo_inmueble)
    print(f"\n🏛️  IBI calculado automáticamente: {ibi:,.2f}$")

    # Solicita un presupuesto anual para reparaciones o gastos extraordinarios
    mant_extra = float(input("🔨 Mantenimiento extraordinario (anual) ($): "))

    gastos_anuales = [
        ("IBI (Impuesto Municipal)", ibi),
        ("Mantenimiento extraordinario", mant_extra),
    ]

    # Diccionario principal que centraliza toda la información y estructuras del análisis
    analisis_completo = {
        "propiedad": propiedad,
        "financiamiento": financiamiento,
        "ingresos": ingresos,
        "gastos_mensuales": gastos_mes,
        "gastos_anuales": gastos_anuales,
        # Conjunto (set) con categorías únicas de gasto
        "categorias_gasto": {"Hipoteca", "Mantenimiento", "Impuestos", "Seguros", "Comunidad"},
        "comunidades_disponibles": tasas_itp,
    }

    return analisis_completo


def mostrar_reporte_completo(datos):
    """
    Genera e imprime en consola el reporte completo de rentabilidad inmobiliaria.

    Parámetros:
        datos (dict): Diccionario con toda la información del análisis.
    """
    # Desempaqueta las secciones principales del diccionario de análisis
    propiedad = datos["propiedad"]
    financ = datos["financiamiento"]
    ingresos = datos["ingresos"]
    gastos_mes = datos["gastos_mensuales"]
    gastos_anuales = datos["gastos_anuales"]

    print("\n\n" + "=" * 70)
    print("📊 ANÁLISIS DE RENTABILIDAD INMOBILIARIA")
    print("=" * 70)

    # INFORMACIÓN BÁSICA
    print("\n🏠 PROPIEDAD")
    print(f"   📍 Dirección: {propiedad['direccion']}")
    print(f"   💰 Precio: {propiedad['precio_compra']:,.0f}$")
    print(f"   📏 Superficie: {propiedad['metros_cuadrados']}m²")
    print(f"   🛏️  Habitaciones: {propiedad['habitaciones']}")
    print(f"   🏘️  Tipo: {propiedad['tipo_inmueble']}")
    print(f"   🏛️  Comunidad: {propiedad['comunidad_autonoma']}")
    print(f"   📐 Precio/m²: {propiedad['precio_por_m2']:,.2f}$")

    # FINANCIAMIENTO
    print("\n💳 FINANCIAMIENTO")
    print(f"   Entrada ({financ['entrada_porcentaje']}%): {financ['entrada_monto']:,.0f}$")
    print(f"   Monto financiado: {financ['monto_financiado']:,.0f}$")
    print(f"   Tasa: {financ['tasa_anual']}% anual")
    print(f"   Plazo: {financ['plazo_años']} años")
    print(f"   Cuota mensual: {financ['cuota_mensual']:,.2f}$")
    print(f"   Total a pagar: {financ['total_a_pagar']:,.0f}$")

    # GASTOS DE COMPRA
    # Obtiene el desglose de impuestos, notaría y total inicial para la región seleccionada
    imp, not_reg, total_compra = calcular_gastos_compra_iniciales(
        propiedad["precio_compra"],
        propiedad["comunidad_autonoma"],
    )
    tasa_itp_propiedad = datos["comunidades_disponibles"][propiedad["comunidad_autonoma"]]

    print("\n📋 GASTOS INICIALES")
    print(f"   ITP ({tasa_itp_propiedad}%): {imp:,.0f}$")
    print(f"   Notaría y registro: {not_reg:,.0f}$")
    print(f"   Total gastos compra: {total_compra:,.0f}$")

    # Capital total necesario al inicio: entrada del préstamo más gastos de compra
    inversion_inicial = financ["entrada_monto"] + total_compra
    print(f"\n💵 INVERSIÓN INICIAL TOTAL: {inversion_inicial:,.0f}$")

    # INGRESOS
    print("\n📈 INGRESOS PROYECTADOS")
    print(f"   Renta mensual: {ingresos['renta_mensual']:,.0f}$")
    print(f"   Meses ocupados: {ingresos['meses_ocupados']}/12")
    print(f"   Tasa ocupación: {ingresos['tasa_ocupacion']:.1f}%")
    print(f"   Ingreso anual: {ingresos['ingreso_anual']:,.0f}$")

    # GASTOS MENSUALES
    print("\n💸 GASTOS MENSUALES")
    print(f"   {gastos_mes[0][0]}: {gastos_mes[0][1]:,.0f}$")
    print(f"   {gastos_mes[1][0]}: {gastos_mes[1][1]:,.0f}$")
    print(f"   {gastos_mes[2][0]}: {gastos_mes[2][1]:,.0f}$")
    total_gastos_mes = calcular_total_lista(gastos_mes)
    print(f"   Subtotal mensual: {total_gastos_mes:,.0f}$")

    # GASTOS ANUALES
    print("\n💸 GASTOS ANUALES EXTRAS")
    print(f"   {gastos_anuales[0][0]}: {gastos_anuales[0][1]:,.0f}$")
    print(f"   {gastos_anuales[1][0]}: {gastos_anuales[1][1]:,.0f}$")

    # Suma los gastos anuales extraordinarios (IBI + mantenimiento extraordinario)
    gastos_anuales_extra = gastos_anuales[0][1] + gastos_anuales[1][1]

    # Gastos anuales totales: gastos mensuales anualizados + extras anuales + 12 cuotas de hipoteca
    total_gastos_anuales = (total_gastos_mes * 12) + gastos_anuales_extra + (financ["cuota_mensual"] * 12)

    # Gastos operativos anuales: excluye la hipoteca para calcular el NOI y el CAP Rate
    total_gastos_anuales_operativos = (total_gastos_mes * 12) + gastos_anuales_extra

    print(f"   Total gastos anuales (con hipoteca): {total_gastos_anuales:,.0f}$")

    # CATEGORÍAS
    print("\n🏷️  CATEGORÍAS DE GASTOS")
    # sorted() convierte el set en una lista ordenada alfabéticamente para imprimirla sin orden arbitrario
    categorias_lista = sorted(datos["categorias_gasto"])
    print(f"   {', '.join(categorias_lista)}")

    # FLUJO DE CAJA
    flujo_mes, flujo_año = calcular_flujo_caja(
        ingresos,
        gastos_mes,
        financ["cuota_mensual"],
    )
    print("\n💰 FLUJO DE CAJA")
    print(f"   Mensual: {flujo_mes:,.2f}$")
    print(f"   Anual: {flujo_año:,.2f}$")

    # RENTABILIDAD
    rent_bruta, rent_neta, cap, roi = calcular_metricas_rentabilidad(
        ingresos["ingreso_anual"],
        total_gastos_anuales_operativos,
        total_gastos_anuales,
        propiedad["precio_compra"],
        inversion_inicial,
    )

    print("\n📊 INDICADORES DE RENTABILIDAD")
    print(f"   Rentabilidad bruta: {rent_bruta:.2f}%")
    print(f"   Rentabilidad neta: {rent_neta:.2f}%")
    print(f"   CAP Rate: {cap:.2f}%")
    print(f"   Recuperación inversión: {abs(roi):.1f} años")

    # EVALUACIÓN
    puntos, recomendacion, semaforo = evaluar_inversion(rent_neta, cap, flujo_mes)

    print("\n🎯 EVALUACIÓN FINAL")
    print(f"   Puntuación: {puntos}/100")
    print(f"   {semaforo} {recomendacion}")

    print("\n" + "=" * 70)


# ============================================
# PROGRAMA PRINCIPAL
# ============================================

# Banner inicial del programa en consola
cabecera = """
╔══════════════════════════════════════════════════════════════════╗
║          🏢 ANALIZADOR DE INVERSIÓN INMOBILIARIA 🏢              ║
║                                                                  ║
║              Análisis de rentabilidad para alquiler              ║
║                          España                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""
print(cabecera)

print("\n💡 Bienvenido al analizador de inversión inmobiliaria")
print("    Este sistema te ayudará a evaluar si comprar una vivienda")
print("    para alquilarla es una buena inversión.\n")

# Ejecuta la captura de datos y construye el diccionario completo del análisis
datos_completos = solicitar_datos_propiedad()

# Genera y muestra en consola el reporte detallado con métricas y evaluación final
mostrar_reporte_completo(datos_completos)

# Notas finales de orientación
print("\n💡 NOTAS IMPORTANTES:")
print("   • Este análisis usa estimaciones generales")
print("   • Rentabilidad neta >6% = Excelente | 4-6% = Buena | <4% = Baja")
print("   • CAP Rate >5% = Recomendado para mercados estables")
print("\n✨ ¡Gracias por usar el Analizador! ✨\n")