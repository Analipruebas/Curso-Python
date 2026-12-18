import warnings                                                                   # Controla advertencias emitidas por librerías externas
warnings.filterwarnings('ignore', category=UserWarning, module='torchvision')    # Oculta avisos de compatibilidad de torchvision

import cv2                                                                        # Conversión de color entre BGR y RGB (OpenCV)
import numpy as np                                                                # Arreglos numéricos y tipado uint8 para imágenes
import streamlit as st                                                            # Interfaz web, spinners y caché de recursos
from gfpgan import GFPGANer                                                       # Restauración facial principal
from basicsr.archs.rrdbnet_arch import RRDBNet                                    # Arquitectura RRDBNet x2 para escalar el fondo
from realesrgan import RealESRGANer                                               # Upsampler de fondo con Real-ESRGAN
from config import CONFIG                                                           # Parámetros centralizados del modelo y pesos
from zeroscratches import EraseScratches                                            # Eliminación de grietas y rayas en fotos antiguas
from PIL import Image                                                             # Conversión y manejo de imágenes PIL


class ImageEnhancer:
    """Clase para manejar el modelo GFPGAN y el procesamiento de imágenes."""       # Documentación general de la clase

    def __init__(self):
        self.model = None                                                         # Caché en instancia para GFPGAN simple (solo caras)
        self.model_with_bg = None                                                 # Caché en instancia para GFPGAN + RealESRGAN
        self._scratch_eraser = None                                               # Caché interno para carga perezosa de EraseScratches

    @property
    def scratch_eraser(self):
        """Lazy loading del EraseScratches con caché."""
        if self._scratch_eraser is None:                                          # Inicializa solo en el primer uso real
            self._scratch_eraser = EraseScratches()                                 # Descarga/carga los pesos de zeroscratches
        return self._scratch_eraser                                                 # Reutiliza la misma instancia en llamadas futuras

    @st.cache_resource
    def load_model_simple(_self):
        """Carga GFPGAN sin RealESRGAN (solo mejora caras)."""
        with st.spinner("Cargando GFPGAN..."):                                     # Muestra indicador en UI durante la carga inicial
            model = GFPGANer(
                model_path=CONFIG['model_url'],                                     # Ruta o URL de pesos de GFPGAN
                upscale=CONFIG['upscale'],                                          # Factor de escalado de salida
                arch=CONFIG['arch'],                                                # Arquitectura del restaurador facial
                channel_multiplier=CONFIG['channel_multiplier'],                    # Multiplicador de canales del modelo
                bg_upsampler=None                                                   # Sin upsampler de fondo (más rápido)
            )
        return model                                                                # Devuelve el modelo cacheado por Streamlit

    @st.cache_resource
    def load_model_with_background(_self):
        """Carga GFPGAN con RealESRGAN (mejora caras + fondo)."""
        with st.spinner("Cargando GFPGAN + RealESRGAN..."):                        # Aviso visual mientras se preparan ambos modelos
            model_bg = RRDBNet(
                num_in_ch=3,                                                        # Canales de entrada (RGB)
                num_out_ch=3,                                                       # Canales de salida (RGB)
                num_feat=64,                                                        # Mapas de características base
                num_block=23,                                                       # Profundidad de bloques residuales
                num_grow_ch=32,                                                     # Crecimiento de canales por bloque denso
                scale=2                                                             # Factor de ampliación del fondo (x2)
            )
            bg_upsampler = RealESRGANer(
                scale=2,                                                            # Coincide con la escala de RRDBNet
                model_path='https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.1/RealESRGAN_x2plus.pth',  # Pesos de RealESRGAN
                model=model_bg,                                                     # Arquitectura de red asociada
                tile=400,                                                           # Tamaño de bloque para limitar memoria
                tile_pad=10,                                                        # Solapamiento entre bloques para evitar bordes
                pre_pad=0,                                                          # Relleno previo de la imagen
                half=False                                                          # Precisión FP32 (más segura en CPU)
            )

            model = GFPGANer(
                model_path=CONFIG['model_url'],                                     # Ruta o URL de pesos de GFPGAN
                upscale=CONFIG['upscale'],                                          # Factor final de escalado
                arch=CONFIG['arch'],                                                # Arquitectura configurada
                channel_multiplier=CONFIG['channel_multiplier'],                    # Multiplicador de canales
                bg_upsampler=bg_upsampler                                           # Conecta RealESRGAN para mejorar el fondo
            )
        return model                                                                # Devuelve el pipeline combinado cacheado

    def _remove_scratches(self, image_bgr: np.ndarray) -> np.ndarray:
        """Elimina rayas/grietas antes de pasar a GFPGAN."""
        img_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)                      # Convierte BGR (OpenCV) a RGB
        pil_img = Image.fromarray(img_rgb)                                          # Crea imagen PIL para EraseScratches

        restored_rgb = self.scratch_eraser.erase(pil_img)                         # Ejecuta la limpieza de grietas

        restored_rgb = np.array(restored_rgb, dtype=np.uint8)                     # Normaliza la salida a arreglo uint8
        restored_bgr = cv2.cvtColor(restored_rgb, cv2.COLOR_RGB2BGR)                # Regresa a BGR para GFPGAN
        return restored_bgr                                                         # Devuelve la imagen lista para restaurar

    def enhance(self, image_bgr, repair_scratches=False, enhance_background=False):
        """
        Mejora una imagen con opciones configurables.

        Args:
            image_bgr: Imagen en formato BGR
            repair_scratches: Si True, repara grietas primero
            enhance_background: Si True, usa RealESRGAN para el fondo
        """
        # Paso 1: Reparar grietas (opcional)
        if repair_scratches:                                                        # Activa preprocesado solo si se solicita
            st.info("🔧 Reparando grietas y arañazos...")                           # Informa el paso en Streamlit
            image_bgr = self._remove_scratches(image_bgr)                           # Limpia rayas antes de restaurar rostros

        # Paso 2: Seleccionar modelo según opciones
        if enhance_background:                                                      # Rama con mejora de fondo
            st.info("✨ Mejorando caras y fondo...")                                # Indica el modo completo
            if self.model_with_bg is None:                                          # Carga perezosa si aún no existe
                self.model_with_bg = self.load_model_with_background()              # Obtiene modelo combinado (o desde caché)
            model = self.model_with_bg                                              # Usa el modelo con RealESRGAN
        else:                                                                       # Rama solo rostros
            st.info("✨ Mejorando caras...")                                       # Indica el modo simple
            if self.model is None:                                                  # Carga perezosa si aún no existe
                self.model = self.load_model_simple()                               # Obtiene GFPGAN simple (o desde caché)
            model = self.model                                                      # Usa el modelo sin upsampler de fondo

        # Paso 3: Aplicar mejora
        _, _, restored_img = model.enhance(
            image_bgr,                                                              # Imagen de entrada en BGR
            has_aligned=False,                                                      # Rostros sin alinear previamente
            only_center_face=False,                                                 # Mejora todos los rostros detectados
            paste_back=True,                                                        # Reintegra los rostros sobre la imagen
            weight=CONFIG['enhancement_weight']                                     # Intensidad de restauración configurada
        )

        return restored_img                                                         # Devuelve la imagen final restaurada