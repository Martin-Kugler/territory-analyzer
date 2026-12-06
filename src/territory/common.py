"""Acuerdos comunes a todos los roles. Lo mantiene el Rol 4: avisad antes de cambiarlo.

FORMATO DE IMAGEN
    array numpy float32 de forma (alto, ancho, 5), valores entre 0 y 1.
    Orden de bandas: ver BANDAS.

FORMATO DE MAPA
    array numpy uint8 de forma (alto, ancho). Cada valor es una clave de CLASES.
"""

CLASES = {
    0: "agua",
    1: "vegetación",
    2: "suelo desnudo",
    3: "edificado",
    4: "cultivo",
}

# Sentinel-2: B02, B03, B04, B08 a 10 m y B11 (remuestreada a 10 m)
BANDAS = ["azul", "verde", "rojo", "nir", "swir"]
AZUL, VERDE, ROJO, NIR, SWIR = range(5)

# Cada píxel de Sentinel-2 mide 10 x 10 m = 0.01 hectáreas
HECTAREAS_POR_PIXEL = 0.01
