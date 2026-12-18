import cv2
import numpy as np
from PIL import Image


def pil_to_bgr(image):
    """
    Convierte una imagen PIL  a formato BGR(OpenCV).

    Args:
        image: Imagen PIL
    Returns:
        numpy array en formato BGR
    """
    # Transforma el objeto de imagen PIL a un arreglo de NumPy para poder manipular sus píxeles matemáticamente
    img_array = np.array(image)

    # Invierte el orden de canales de RGB (estándar en PIL) a BGR (estándar en OpenCV y GFPGAN)
    # para que los colores no se vean alterados al procesar o guardar la imagen
    img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)

    # Devuelve la imagen lista para funciones de OpenCV o modelos que esperan BGR
    return img_bgr

def bgr_to_pil(image_bgr):
    """
    Convierte una imagen BGR (OpenCV) a formato PIL.

    Args:
        image_bgr: numpy array en formato BGR
    
    Returns:
        Image PIL

    """
    # Reordena los canales de color de BGR (OpenCV) a RGB (PIL) para que los colores se vean naturales
    # (corregido: antes usaba cv2.COLOR_RGB2BGR, que invertía en sentido contrario)
    img_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)

    # Transforma el arreglo numérico de NumPy en un objeto de imagen de Pillow (PIL.Image)
    # para poder guardarlo, redimensionarlo o mostrarlo con herramientas de PIL
    pil_image = Image.fromarray(img_rgb)

    # Devuelve la imagen ya en formato PIL
    return pil_image


def load_image(uploaded_file):
    """
    Carga una imagen desde un archivo subido.

    Args:
        uploaded_file: Archivo subido por Streamlit

    Returns:
        Imagen PIL en formato RGB
    """
    # Abre el archivo recibido desde Streamlit y lo normaliza a 3 canales RGB (Rojo, Verde, Azul)
    # para evitar fallos si la foto original viene en escala de grises ('L'), transparencia ('RGBA') o paleta ('P')
    image = Image.open(uploaded_file).convert("RGB")

    # Devuelve la imagen lista para mostrarse en la interfaz o pasarse a funciones de conversión y mejora
    return image