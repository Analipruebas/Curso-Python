# ===========================================================
# CALCULADORA DE FITNESS Y SALUD PERSONAL
# ===========================================================


def calcular_IMC(peso_kg, altura_m):
    """
    Calcula el Índice de Masa Corporal (IMC) dado el peso en kilogramos y la altura en metros.

    Fórmula: IMC = peso (kg) / (altura (m))^2

    Parámetros:
        peso_kg (float): Peso en kilogramos.
        altura_m (float): Altura en metros.

    Retorna:
        float: El IMC calculado.
    """
    # Eleva la altura al cuadrado con el operador '**' y divide el peso entre ese resultado
    imc = peso_kg / (altura_m**2)
    return imc


def es_peso_saludable(imc):
    """
    Determina si el IMC está dentro del rango saludable.

    Rango saludable: 18.5 <= IMC < 24.9

    Parámetros:
        imc (float): Índice de Masa Corporal.

    Retorna:
        bool: True si el IMC está en el rango saludable, False de lo contrario.
    """
    # Combina dos comparaciones con 'and'; ambas deben cumplirse para retornar True
    return imc >= 18.5 and imc <= 24.9


def tiene_sobrepeso(imc):
    """
    Determina si una persona tiene sobrepeso según su IMC.

    Criterio médico: Se considera sobrepeso cuando el IMC es mayor o igual a 25.

    Parámetros:
        imc (float): Índice de Masa Corporal calculado.

    Retorna:
        bool: True si hay sobrepeso (IMC >= 25), False si no hay sobrepeso (IMC < 25).
    """
    # Retorna un booleano directamente a partir de la comparación con el umbral 25
    return imc >= 25


def tiene_bajo_peso(imc):
    """
    Determina si una persona tiene bajo peso según su IMC.

    Criterio médico: Se considera bajo peso cuando el IMC es menor a 18.5.

    Parámetros:
        imc (float): Índice de Masa Corporal calculado.

    Retorna:
        bool: True si hay bajo peso (IMC < 18.5), False si no hay bajo peso (IMC >= 18.5).
    """
    # Retorna True únicamente cuando el valor está por debajo de 18.5
    return imc < 18.5


def calcular_calorias_diarias(peso_kg, altura_cm, edad, es_hombre):
    """
    Calcula las calorías diarias recomendadas usando la fórmula de Harris-Benedict.

    Fórmula:
- Para hombres: 88.362 + (13.397 * peso en kg) + (4.799 * altura en cm) - (5.677 * edad)
- Para mujeres: 447.593 + (9.247 * peso en kg) + (3.098 * altura en cm) - (4.330 * edad)

    Parámetros:
        peso_kg (float): Peso en kilogramos.
        altura_cm (float): Altura en centímetros.
        edad (int): Edad en años.
        es_hombre (bool): True si es hombre, False si es mujer.

    Retorna:
        float: Las calorías diarias calculadas según el sexo.
    """
    # Calcula la estimación basal (en reposo) aplicando los coeficientes para hombre
    calorias_hombre = 88.362 + (13.397 * peso_kg) + (4.799 * altura_cm) - (5.677 * edad)

    # Calcula la estimación basal (en reposo) aplicando los coeficientes para mujer
    calorias_mujer = 447.593 + (9.247 * peso_kg) + (3.098 * altura_cm) - (4.330 * edad)

    # Truco aritmético con booleanos: si es_hombre es True (1), (1 - es_hombre) vale 0 y anula calorias_mujer
    return es_hombre * calorias_hombre + (1 - es_hombre) * calorias_mujer


def calcular_agua_diaria(peso_kg):
    """
    Calcula los litros de agua recomendados por día.

    Recomendación médica: Se recomienda beber 35 mililitros de agua por cada kilogramo de peso corporal.

    Parámetros:
        peso_kg (float): Peso en kilogramos.

    Retorna:
        float: Litros de agua recomendados.
    """
    # Multiplica el peso por 35 ml/kg para obtener el volumen diario en mililitros
    militros_agua = peso_kg * 35

    # División real ('/') de mililitros entre 1000 para expresar el resultado en litros
    litros_agua = militros_agua / 1000
    return litros_agua


def calcular_ritmo_cardiaco_maximo(edad):
    """
    Calcula el ritmo cardíaco máximo recomendado durante el ejercicio.

    Fórmula médica: 220 - edad

    Parámetros:
        edad (int): Edad en años.

    Retorna:
        int: Pulsaciones por minuto máximas recomendadas.
    """
    # Fórmula lineal estimada restando la edad actual a la constante 220
    return 220 - edad


def generar_reporte_completo(nombre, peso_kg, altura_m, edad, es_hombre):
    """
    Genera un reporte completo de salud y fitness en consola.

    Parámetros:
        nombre (str): Nombre de la persona.
        peso_kg (float): Peso en kilogramos.
        altura_m (float): Altura en metros.
        edad (int): Edad en años.
        es_hombre (bool): True si es hombre, False si es mujer.
    """
    # Repite el carácter '=' 60 veces para formar un borde visual
    print("=" * 60)
    print(f"📊 REPORTE DE FITNESS Y SALUD - {nombre}")
    print("=" * 60)

    # Invoca las funciones de cálculo; se convierte altura_m a cm porque Harris-Benedict usa centímetros
    imc = calcular_IMC(peso_kg, altura_m)
    calorias_diarias = calcular_calorias_diarias(peso_kg, altura_m * 100, edad, es_hombre)
    agua_diaria = calcular_agua_diaria(peso_kg)
    fc_maximo = calcular_ritmo_cardiaco_maximo(edad)

    # Imprime el resumen de los datos de entrada
    print("\n👤 Datos Personales:")
    print(f"    Peso: {peso_kg} kg")
    print(f"    Altura: {altura_m} m")
    print(f"    Edad: {edad} años")
    print(f"    ¿Hombre?: {es_hombre}")

    # Muestra el IMC formateado a 2 decimales (:.2f) junto con las banderas booleanas de rango
    print("\n💪 Índice de Masa Corporal (IMC):")
    print(f"  Tu IMC es: {imc:.2f}")
    print(f"  ¿Peso saludable?: {es_peso_saludable(imc)}")
    print(f"  ¿Sobrepeso?: {tiene_sobrepeso(imc)}")
    print(f"  ¿Bajo peso?: {tiene_bajo_peso(imc)}")

    # Redondea calorías a entero (0 decimales) y litros de agua a 2 decimales
    print("\n🍽️ Nutrición:")
    print(f"  Calorías diarias recomendadas: {round(calorias_diarias, 0)} kcal")
    print(f"  Agua diaria recomendada: {round(agua_diaria, 2)} litros")

    # Calcula el rango aeróbico moderado-vigoroso (60% a 80% de la frecuencia cardíaca máxima)
    print("\n❤️ Zona Cardíaca:")
    print(f"  Frecuencia cardíaca máxima: {fc_maximo} bpm")
    print(f"  Zona de cardio óptima: {round(fc_maximo * 0.6, 0)} - {round(fc_maximo * 0.8, 0)} bpm")

    print("\n" + "=" * 60)


# ============================
# PROGRAMA PRINCIPAL
# ============================

# Cadena multilínea con caracteres box-drawing para el encabezado en consola
cabecera = """
╔════════════════════════════════════════════════════════════╗
║     💪 CALCULADORA DE FITNESS Y SALUD PERSONAL 💪         ║
║                                                            ║
║        ¡Descubre tus métricas de salud óptimas!            ║
╚════════════════════════════════════════════════════════════╝
"""

print(cabecera)

# Captura datos desde consola y convierte peso/altura a float y edad a int
nombre = input("\n👤 ¿Cuál es tu nombre?: ")
peso = float(input("⚖️ ¿Cuánto pesas? (kg): "))
altura = float(input("📏 ¿Cuánto mides? (metros, ej: 1.75): "))
edad = int(input("🎂 ¿Cuántos años tienes?: "))
sexo = input("⚤ ¿Eres hombre o mujer? (H/M): ")

# Normaliza la entrada (quita espacios, pasa a minúsculas) y verifica si coincide con 'h' o 'hombre'
es_hombre = sexo.strip().lower() in ("h", "hombre")

# Llama a la función orquestadora con todos los valores recolectados
generar_reporte_completo(nombre, peso, altura, edad, es_hombre)

print("\n✨ ¡Cuida tu salud! ✨")