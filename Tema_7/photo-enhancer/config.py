# Permite interactuar con el sistema operativo (por ejemplo, manejar rutas, carpetas o variables de entorno)
import os

PAGE_CONFIG = {
    "page_title": "Mejorador de Fotos con IA",
    "page_icon": "✨",
    "layout": "centered"
}


# Centraliza los ajustes del proyecto en un diccionario para cambiarlos fácilmente en un solo lugar
CONFIG = {
    # Indica dónde descargar o localizar los pesos preentrenados de GFPGAN v1.3 para restaurar rostros
    # (corregido: se eliminó la coma doble ',,' que causaba error de sintaxis)
    "model_url": "https://github.com/TencentARC/GFPGAN/releases/download/v1.3.0/GFPGANv1.3.pth",
    # Define el factor de escalado final de la imagen (por ejemplo, 2x su tamaño original)
    "upscale": 2,
    # Selecciona la arquitectura del generador en GFPGAN ("clean" corresponde a la versión v1.3 limpia)
    "arch": "clean",
    # Controla el multiplicador de canales de la red neuronal para ajustar su capacidad y uso de memoria
    "channel_multiplier": 2,
    # Controla cuánto peso tiene la restauración facial de GFPGAN frente al rostro original (0.0 = original, 1.0 = máxima restauración)
    "enhancement_weight": 0.5,

    # Define las extensiones de archivo aceptadas para validar o filtrar las imágenes subidas por el usuario
    "allowed_formats": ["jpg", "jpeg", "png"],
}

