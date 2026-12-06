"""ROL 4 - Evaluación, integración y memoria.

Aquí va: referencia (WorldCover / etiquetas propias), métricas
(matriz de confusión, IoU) y figuras compartidas.
"""
import numpy as np

from territory.common import CLASES


def matriz_confusion(mapa: np.ndarray, referencia: np.ndarray) -> np.ndarray:
    """Fila = clase real, columna = clase predicha."""
    n = len(CLASES)
    matriz = np.zeros((n, n), dtype=np.int64)
    np.add.at(matriz, (referencia.ravel(), mapa.ravel()), 1)
    return matriz


def exactitud(mapa: np.ndarray, referencia: np.ndarray) -> float:
    return float((mapa == referencia).mean())


def iou_por_clase(mapa: np.ndarray, referencia: np.ndarray) -> dict[str, float]:
    resultado = {}
    for k, nombre in CLASES.items():
        inter = np.logical_and(mapa == k, referencia == k).sum()
        union = np.logical_or(mapa == k, referencia == k).sum()
        resultado[nombre] = float(inter / union) if union else float("nan")
    return resultado
