"""ROL 1 - Datos y preprocesado.

Aquí va: descarga de Sentinel-2, carga de recortes, máscara de nubes,
remuestreo de B11, normalización y registro entre fechas.

De momento `cargar_imagen` devuelve una escena FALSA para que todo el
proyecto funcione desde el primer día. Sustituidla por la carga real.
"""
import numpy as np

from territory.common import CLASES

# Firma espectral falsa por clase: azul, verde, rojo, nir, swir
_FIRMAS = np.array([
    [0.10, 0.10, 0.05, 0.02, 0.01],  # agua
    [0.03, 0.08, 0.04, 0.50, 0.20],  # vegetación
    [0.15, 0.20, 0.25, 0.30, 0.40],  # suelo desnudo
    [0.25, 0.25, 0.25, 0.28, 0.45],  # edificado
    [0.05, 0.10, 0.08, 0.35, 0.25],  # cultivo
], dtype=np.float32)


def escena_falsa(fecha: str, tam: int = 128) -> np.ndarray:
    """Imagen sintética por bloques. La fecha '2' cambia una zona."""
    rng = np.random.default_rng(0)
    mapa = np.full((tam, tam), 1, dtype=np.uint8)
    mapa[: tam // 3, :] = 4                       # franja de cultivo
    mapa[:, : tam // 5] = 0                       # río a la izquierda
    mapa[tam // 2 :, tam // 2 :] = 3              # ciudad
    mapa[tam // 2 :, tam // 4 : tam // 2] = 2     # suelo desnudo
    if fecha.endswith("2"):
        mapa[: tam // 3, tam // 2 :] = 3          # cultivo -> edificado
    img = _FIRMAS[mapa] + rng.normal(0, 0.01, (tam, tam, 5)).astype(np.float32)
    return np.clip(img, 0, 1).astype(np.float32)


def cargar_imagen(fecha: str) -> np.ndarray:
    """Devuelve una imagen (alto, ancho, 5) con valores 0-1. TODO Rol 1."""
    return escena_falsa(fecha)
