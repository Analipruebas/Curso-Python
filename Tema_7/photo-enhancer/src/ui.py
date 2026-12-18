# Importa la librería Streamlit con el alias estándar 'st' para construir interfaces web desde Python
import streamlit as st

# Dibuja el encabezado principal en la página web para dar título a la aplicación
#st.title("Hola desde Streamlit")

# Crea un campo de texto interactivo en pantalla y guarda lo que el usuario escriba en la variable 'nombre'
#nombre = st.text_input("Tu nombre:")

# Muestra un botón y ejecuta el bloque interno únicamente cuando el usuario hace clic en él
#if st.button("Saludar"):
    # Renderiza el saludo personalizado en la interfaz usando el texto ingresado en 'nombre'
    #st.write(f"Hola, {nombre}.")

# Importa el diccionario CONFIG desde el módulo config para acceder a los ajustes centralizados del proyecto
from config import CONFIG

# Importa la clase Image de Pillow (PIL) para abrir, convertir canales y guardar imágenes en el proyecto
from PIL import Image

# Importa la librería NumPy con el alias estándar 'np' para trabajar con arreglos numéricos multidimensionales
import numpy as np

# Importa la librería OpenCV (cv2) para procesamiento de imágenes, dibujo y conversiones de espacio de color
import cv2

# Importa el módulo estándar 'io' de Python para trabajar con flujos de datos en memoria (como BytesIO)
import io

def render_header():
    """
    Renderiza el encabezado de la aplicación
    """
    # Muestra el título principal de la app en la parte superior para identificar de qué trata la herramienta
    st.title("✨ Mejorador de Calidad de Fotos")

    # Añade una breve descripción debajo del título para indicar al usuario qué acción debe realizar y con qué tecnología
    st.markdown("Sube una foto y mejora su calidad con IA (GFPGAN)")

def render_file_uploader():
    """
    Renderiza el componente de carga de archivos

    Returns: 
         UploadedFile o None
    """
    # Crea el widget para subir archivos en la interfaz y guarda el archivo subido (o None si aún no se carga nada)
    uploaded_file = st.file_uploader(
        # Texto visible que etiqueta el campo de carga de archivos para el usuario
        "Selecciona una imagen",
        # Restringe las extensiones permitidas usando la lista definida en CONFIG (por ejemplo, jpg, jpeg, png)
        type=CONFIG["allowed_formats"],
        # Muestra un texto de ayuda al pasar el cursor o debajo del componente para orientar al usuario
        help="Sube una foto para mejorar su calidad",
    )

    # Devuelve el objeto UploadedFile (o None) para pasarlo luego a load_image y al flujo de restauración
    return uploaded_file


def render_interactive_slider(original_image, restored_image):
    """
    Renderiza el comparador interactivo con slider

    Args:
       original_image = Imagen original  (PIL Image)
       restored_image: Imagen restauraa (PIL Image)
    """
    # Dibuja una línea divisoria horizontal para separar visualmente esta sección del resto de la interfaz
    st.markdown("---")

    # Muestra un subtítulo de sección para indicar que aquí comienza el comparador de imágenes
    st.subheader("🔄 Comparador Interactivo")

    # Crea un control deslizante numérico (0 a 100, iniciado en 50) y guarda la posición elegida en slider_value
    slider_value = st.slider(
        # Etiqueta descriptiva del control (útil para accesibilidad o lectores de pantalla)
        "Desliza para comparar",
        min_value=0,
        max_value=100,
        value=50,
        # Oculta la etiqueta de texto encima del slider para dejar una interfaz más limpia
        label_visibility="collapsed",
    )

    # Comprueba si la imagen restaurada tiene dimensiones distintas (ancho, alto) a la original
    if original_image.size != restored_image.size:
        # Ajusta la imagen restaurada al tamaño exacto de la original usando resampling Lanczos
        # para mantener buena nitidez al compararlas o combinarlas
        restored_image = restored_image.resize(original_image.size, Image.LANCZOS)

    # Obtiene el ancho total en píxeles de la imagen original (ya alineada en tamaño con la restaurada)
    width = original_image.width

    # Calcula en qué columna de píxeles cae el corte según el porcentaje del slider (0 a 100)
    # y convierte el resultado a entero para usarlo como coordenada o índice
    split_pos = int(width * slider_value / 100)

    # Crea un lienzo nuevo en blanco de tamaño (ancho, alto) igual al de la imagen original en formato RGB
    combined = Image.new("RGB", original_image.size)

    # Recorta la franja izquierda (desde x=0 hasta x=split_pos) de la imagen original y la pega en la esquina (0, 0)
    combined.paste(original_image.crop((0, 0, split_pos, original_image.height)), (0, 0))

    # Recorta la franja derecha (desde x=split_pos hasta x=width) de la imagen restaurada y la pega a partir de (split_pos, 0)
    combined.paste(restored_image.crop((split_pos, 0, width, original_image.height)), (split_pos, 0))

    # Añade línea divisoria
    # Convierte la imagen compuesta de PIL a un arreglo de NumPy para poder dibujarle encima con OpenCV
    combined_array = np.array(combined)

    # Traza una línea vertical blanca de 3 píxeles de grosor exactamente en la posición del corte (split_pos)
    cv2.line(
        combined_array,               # Arreglo de imagen sobre el que se dibuja
        (split_pos, 0),               # Punto inicial arriba en x=split_pos, y=0
        (split_pos, combined.height), # Punto final abajo en x=split_pos, y=alto total de la imagen
        (255, 255, 255),              # Color blanco en formato RGB (coincide con la imagen combinada)
        3,                            # Grosor de la línea en píxeles
    )

    # Muestra la imagen resultante en la interfaz ajustándola al ancho del contenedor padre
    st.image(combined_array, width="stretch")


def render_download_button(restored_image):
    """
    Renderiza el botón de descarga.

    Args:
        restored_image : Imagen restaurada (PIL Image)
    """
    # Añade una línea separadora horizontal antes de la sección de descarga
    st.markdown("---")

    # Crea un buffer binario en memoria para guardar la imagen sin escribir archivos temporales en disco
    buf = io.BytesIO()

    # Codifica y escribe la imagen PIL restaurada en formato PNG dentro del buffer en memoria
    restored_image.save(buf, format="PNG")

    # Renderiza el botón de descarga en la interfaz con los bytes generados y el nombre de archivo sugerido
    st.download_button(
        label="💾 Descargar Imagen Mejorada", # Texto visible dentro del botón
        data=buf.getvalue(),                 # Extrae los bytes contenidos en el buffer para descargarlos
        file_name="foto_mejorada.png",       # Nombre predeterminado con el que se guardará el archivo
        mime="image/png",                    # Tipo MIME que indica al navegador que el contenido es una imagen PNG
        width="stretch",                     # Ajusta el ancho del botón al contenedor disponible
    )

def render_instructions():
    """Renderiza las instrucciones de uso."""
    # Muestra un cuadro informativo azul en la pantalla indicando al usuario que suba una imagen para iniciar
    st.info("👆 Sube una imagen para comenzar")

    # Crea un bloque plegable ("acordeón") con el encabezado "ℹ️ ¿Cómo funciona?" para no saturar la pantalla inicial
    with st.expander("ℹ️ ¿Cómo funciona?"):
        # Renderiza en formato Markdown el paso a paso del flujo y los casos de uso recomendados
        st.markdown("""
1. **Sube una foto** usando el botón de arriba
2. **Selecciona opciones** de procesamiento (opcional):
  - 🔧 **Reparar grietas**: Elimina rayas y arañazos
  - ✨ **Mejorar fondo**: Mejora calidad del fondo (más lento)
3. **Haz clic en "Mejorar Calidad"** y espera unos segundos
4. **Compara los resultados** con el slider interactivo
5. **Descarga** tu foto mejorada
        
        **Ideal para:**
- 📸 Fotos antiguas o de baja resolución
- 👤 Retratos y selfies
- 🖼️ Imágenes con caras borrosas
- 🔧 Fotos con grietas o arañazos
        """)