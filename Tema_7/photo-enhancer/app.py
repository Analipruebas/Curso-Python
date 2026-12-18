# Importa la clase ImageEnhancer desde src.models para encapsular la carga del modelo GFPGAN y la mejora facial
from src.models import ImageEnhancer

# Importa las funciones auxiliares de conversión de color/formato y carga de imágenes desde src.utils
from src.utils import pil_to_bgr, bgr_to_pil, load_image

# Importa los componentes visuales definidos en el módulo src/ui.py
from src.ui import (
    render_header,            # Encabezado y título de la aplicación
    render_file_uploader,     # Selector para subir la imagen
    render_instructions,      # Mensajes guía y bloque de ayuda expandible
    render_interactive_slider, # Comparador interactivo antes/después
    render_download_button,   # Botón para descargar la imagen procesada en PNG
)

# Importa Streamlit para controlar el flujo y estado de la interfaz web
import streamlit as st


# Importa tanto el diccionario de opciones generales como la configuración de la página desde config.py
from config import CONFIG, PAGE_CONFIG

# Aplica los parámetros de la página (título, ícono, layout, etc.) desempaquetando el diccionario PAGE_CONFIG
st.set_page_config(**PAGE_CONFIG)


def main():
    """Función principal de la aplicación."""
    # Dibuja el título y la descripción inicial de la app
    render_header()

    # Inicializa el modelo de mejora (conviene cachearlo para no recargarlo en cada interacción)
    enhancer = ImageEnhancer()
    st.success("✅ Modelos listos")

    # Muestra el control para subir la imagen desde el equipo
    uploaded_file = render_file_uploader()

    if uploaded_file is not None:
        # Construye un identificador del archivo para detectar si el usuario cambió de foto
        file_key = f"{uploaded_file.name}_{uploaded_file.size}"
        if st.session_state.get("current_file_key") != file_key:
            # Guarda la clave nueva y limpia resultados anteriores para no mezclar fotos
            st.session_state["current_file_key"] = file_key
            st.session_state.pop("restored_image", None)
            st.session_state.pop("original_image", None)

        # Lee el archivo subido como imagen PIL y lo convierte a BGR (formato esperado por OpenCV/GFPGAN)
        original_image = load_image(uploaded_file)
        img_bgr = pil_to_bgr(original_image)

        # Divide la vista previa en dos columnas para colocar original y resultado lado a lado
        col1, col2 = st.columns(2)

        with col1:
            # Muestra la foto original antes de procesarla
            st.subheader("📷 Original")
            st.image(original_image, width="stretch")

        # Separa visualmente la vista previa de los controles de procesamiento
        st.markdown("---")
        st.subheader("⚙️ Opciones de Mejora")

        # Coloca las casillas de opciones en dos columnas para ahorrar espacio vertical
        col_opt1, col_opt2 = st.columns(2)
        with col_opt1:
            # Activa o desactiva la reparación de rayas/grietas en el procesamiento
            repair_scratches = st.checkbox(
                "🔧 Reparar grietas",
                value=False,
                help="Elimina rayas y arañazos de la foto",
            )
        with col_opt2:
            # Captura la preferencia del usuario para mejorar el fondo
            enhance_background = st.checkbox(
                "✨ Mejorar calidad fondo",
                value=False,
                help="Usa RealESRGAN para mejorar el fondo (más lento)",
            )

        st.markdown("---")

        # Dispara el procesamiento solo cuando el usuario presiona el botón principal
        if st.button("✨ Mejorar Calidad", type="primary", width="stretch"):
            # Muestra un indicador de carga mientras corre la inferencia
            with st.spinner("Procesando con IA... ⏳"):
                # Ejecuta el modelo sobre la imagen BGR con las opciones seleccionadas
                restored_bgr = enhancer.enhance(
                    img_bgr,
                    repair_scratches=repair_scratches,
                    enhance_background=enhance_background,
                )
                # Convierte el resultado BGR de vuelta a PIL para mostrarlo y guardarlo en memoria
                restored_image = bgr_to_pil(restored_bgr)

                # Persiste ambas imágenes en session_state para conservarlas tras st.rerun()
                st.session_state["restored_image"] = restored_image
                st.session_state["original_image"] = original_image

                st.success("✅ ¡Imagen mejorada!")
                # Fuerza un nuevo ciclo de renderizado para reflejar el estado actualizado
                st.rerun()

        # Renderiza el resultado y los controles finales solo si ya existe una imagen procesada
        if "restored_image" in st.session_state:
            with col2:
                # Muestra la imagen restaurada en la columna derecha
                st.subheader("✨ Mejorada")
                st.image(st.session_state["restored_image"], width="stretch")

            # Dibuja el comparador interactivo entre original y mejorada
            render_interactive_slider(
                st.session_state["original_image"],
                st.session_state["restored_image"],
            )

            # Muestra el botón para descargar el resultado en PNG
            render_download_button(st.session_state["restored_image"])
    else:
        # Si aún no hay archivo subido, muestra la guía inicial de uso
        render_instructions()


# Ejecuta main() solo si este archivo se corre directamente como script principal,
# evitando que se ejecute si el módulo es importado desde otro archivo
if __name__ == "__main__":
    main()