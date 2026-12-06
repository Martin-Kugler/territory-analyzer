"""ROL 3 - Cambios y serie temporal.

Aquí va: comparación de mapas, matriz de transiciones, informe de áreas y,
como extensión, n fechas, tasas, estacional vs. permanente y anomalías.

Trabajad con mapas inventados hasta que existan los reales.
"""
import numpy as np

from territory.common import CLASES, HECTAREAS_POR_PIXEL


def comparar(mapa1: np.ndarray, mapa2: np.ndarray) -> np.ndarray:
    """Matriz de transiciones: fila = clase en fecha 1, columna = clase en fecha 2."""
    n = len(CLASES)
    matriz = np.zeros((n, n), dtype=np.int64)
    np.add.at(matriz, (mapa1.ravel(), mapa2.ravel()), 1)
    return matriz


def informe(transiciones: np.ndarray) -> None:
    """Imprime los cambios en hectáreas. TODO Rol 3: añadir 'qué puede ser'."""
    print("Cambios detectados (hectáreas):")
    hay_cambios = False
    for i, antes in CLASES.items():
        for j, despues in CLASES.items():
            if i != j and transiciones[i, j] > 0:
                ha = transiciones[i, j] * HECTAREAS_POR_PIXEL
                print(f"  {antes} -> {despues}: {ha:.2f} ha")
                hay_cambios = True
    if not hay_cambios:
        print("  (ninguno)")
