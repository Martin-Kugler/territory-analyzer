"""ROL 2 - Reconocimiento.

Aquí va: índices (NDVI, NDWI, NDBI), segmentación, descriptores de forma y
textura y las reglas que deciden la clase de cada región.

De momento `clasificar` usa tres umbrales simples sobre índices. Mejoradlo.
"""
import numpy as np

from territory.common import NIR, ROJO, SWIR, VERDE


def indice(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Índice normalizado (a - b) / (a + b)."""
    return (a - b) / (a + b + 1e-6)


def clasificar(imagen: np.ndarray) -> np.ndarray:
    """Imagen (alto, ancho, 5) -> mapa (alto, ancho) con claves de CLASES. TODO Rol 2."""
    ndvi = indice(imagen[..., NIR], imagen[..., ROJO])
    ndwi = indice(imagen[..., VERDE], imagen[..., NIR])
    ndbi = indice(imagen[..., SWIR], imagen[..., NIR])

    mapa = np.full(ndvi.shape, 2, dtype=np.uint8)   # por defecto: suelo desnudo
    mapa[ndbi > 0.1] = 3                            # edificado
    mapa[ndvi > 0.4] = 4                            # cultivo
    mapa[ndvi > 0.8] = 1                            # vegetación densa
    mapa[ndwi > 0.3] = 0                            # agua
    return mapa
