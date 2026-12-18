def cabecera():
    """Muestra la cabecera de la aplicación en consola."""
    # Cadena raw (r""") para que caracteres como '\' se traten como texto literal y no como secuencias de escape
    titulo = r"""
  ______                              ______                   
  / ____/____ _ ____ ___   ___   _____/_  __/____ _ ____ _ _____
 / / __ / __ `// __ `__ \ / _ \ / ___/ / /  / __ `// __ `// ___/
/ /_/ // /_/ // / / / / //  __// /    / /  / /_/ // /_/ /(__  ) 
\____/ \__,_//_/ /_/ /_/ \___//_/    /_/   \__,_/ \__, //____/  
                                                 /____/          
            🎮 ¡Crea tu identidad gamer! 🎮                                                                                                                                                                                                                                                                        
"""
    # Envía el banner a la salida estándar (consola)
    print(titulo)


def crear_tag_basico(nombre):
    """Crea un gamertag básico usando las primeras 4 letras del nombre.

    Args:
        nombre (str): Nombre del usuario.

    Returns:
        str: Gamertag básico con hasta 4 caracteres (si el nombre es más corto, devuelve todo).
    """
    # El slicing [:4] es seguro aunque len(nombre) sea menor que 4; no lanza IndexError
    tag = nombre[:4]
    return tag


def crear_tag_invertido(nombre):
    """Crea un gamertag invirtiendo todo el texto del nombre.

    Args:
        nombre (str): Nombre del usuario.

    Returns:
        str: Nombre escrito de atrás hacia adelante.
    """
    # Sintaxis [inicio:fin:paso]; con inicio y fin vacíos y paso -1 recorre toda la cadena al revés
    tag = nombre[::-1]
    return tag


def crear_tag_intercalado(nombre, apellido):
    """Imprime un gamertag combinando iniciales y restos de nombre y apellido.

    Args:
        nombre (str): Nombre del usuario.
        apellido (str): Apellido del usuario.
    """
    # Obtiene el primer carácter de cada texto (requiere que ambos tengan al menos 1 carácter)
    inicial_nombre = nombre[0]
    inicial_apellido = apellido[0]

    # Obtiene desde el índice 1 hasta el final (si tiene 1 letra, queda como cadena vacía "")
    resto_nombre = nombre[1:]
    resto_apellido = apellido[1:]

    # sep="" evita que print() inserte espacios entre los argumentos concatenados
    print("3. TAG INTERCALADO: ", inicial_nombre, inicial_apellido, resto_nombre, resto_apellido, sep="")


def crear_tag_elite(nombre):
    """Imprime un gamertag usando las primeras 2 y últimas 2 letras del nombre.

    Args:
        nombre (str): Nombre del usuario.
    """
    # Primeros dos caracteres (índices 0 y 1)
    inicio = nombre[:2]

    # Últimos dos caracteres; los índices negativos cuentan desde el final de la cadena
    final = nombre[-2:]

    # Une inicio y final sin espacios entre ellos
    print("4. TAG ELITE: ", inicio, final, sep="")


def crear_tag_numero(nombre, numero_favorito):
    """Imprime un gamertag con las primeras 5 letras del nombre y un número.

    Args:
        nombre (str): Nombre del usuario.
        numero_favorito (str | int): Número favorito del usuario.
    """
    # Toma hasta 5 caracteres del nombre y pega el valor de numero_favorito al final
    print("5. TAG CON NUMERO : ", nombre[:5], numero_favorito, sep="")


def mostrar_estadisticas(nombre):
    """Muestra en consola la longitud, primera y última letra del nombre.

    Args:
        nombre (str): Nombre del usuario.
    """
    # len() cuenta el número total de caracteres (incluyendo espacios o tildes)
    longitud_nombre = len(nombre)

    print("\n📊 ESTADÍSTICAS DE TU NOMBRE:")
    print(f"Nombre completo: {nombre}")
    print(f"Longitud del Nombre: {longitud_nombre}")
    # f-string permite interpolar expresiones directamente dentro del texto
    print(f"Primera letra: {nombre[0]}")
    print(f"Ultima letra: {nombre[-1]}")


def generar_todas_opciones(nombre, apellido, numero):
    """Genera y muestra todas las opciones de gamertags disponibles.

    Args:
        nombre (str): Nombre del usuario.
        apellido (str): Apellido del usuario.
        numero (str | int): Número favorito del usuario.
    """
    print("\n====================================")
    print("🎯 TUS OPCIONES DE GAMERTAG:")
    print("====================================")

    # Captura el valor retornado para reutilizarlo o inspeccionarlo antes de imprimir
    tag_basico = crear_tag_basico(nombre)
    print("\n1. TAG BÁSICO:", tag_basico)

    # Evalúa crear_tag_invertido(nombre) y pasa su retorno directo a print()
    print("2. TAG INVERTIDO:", crear_tag_invertido(nombre))

    # Invoca funciones que realizan su propio print() en lugar de devolver un string
    crear_tag_intercalado(nombre, apellido)
    crear_tag_elite(nombre)
    crear_tag_numero(nombre, numero)

    print("\n====================================")


# ====================
# Aplicacion principal
# ====================
# 1. Muestra el encabezado inicial
cabecera()

# 2. Lee entradas del usuario (.strip() elimina espacios en blanco al inicio y al final)
nombre = input("\n 👤Introduce tu nombre: ").strip()
apellido = input("\n 📝Introduce tu apellido: ").strip()
numero = input("\n 🔢Introduce tu numero favorito: ").strip()

# Valida que nombre y apellido no queden vacíos antes de indexar nombre[0] o apellido[0]
if not nombre or not apellido:
    print("\n ⚠️ Debes ingresar al menos un carácter para el nombre y el apellido.")
else:
    # 3. Muestra métricas básicas del nombre
    mostrar_estadisticas(nombre)

    # 4. Genera y muestra todas las variantes de gamertag
    generar_todas_opciones(nombre, apellido, numero)

    # 5. Mensaje de cierre
    print("\n ✨ ¡Elige tu favorito y conquista el mundo gamer! ✨ ")