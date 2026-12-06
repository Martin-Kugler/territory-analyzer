"""Punto de entrada: carga dos fechas, clasifica, compara y evalúa.

Ejecutar con:  uv run main.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from territory.change.compare import comparar, informe
from territory.common import CLASES
from territory.data.loader import cargar_imagen
from territory.evaluation.metrics import exactitud, iou_por_clase
from territory.recognition.classifier import clasificar

ZONA = "Alcalá de Henares"
FECHA_1, FECHA_2 = "fecha1", "fecha2"


def main() -> None:
    print(f"Zona: {ZONA}")

    # 1. Datos (Rol 1)
    img1, img2 = cargar_imagen(FECHA_1), cargar_imagen(FECHA_2)

    # 2. Reconocimiento (Rol 2)
    mapa1, mapa2 = clasificar(img1), clasificar(img2)

    # 3. Cambios (Rol 3)
    informe(comparar(mapa1, mapa2))

    # 4. Evaluación (Rol 4). Con datos reales se usará una referencia externa;
    #    mientras tanto, la "referencia" es el propio mapa de la fecha 1.
    print(f"Exactitud (de prueba): {exactitud(mapa1, mapa1):.2f}")
    print("IoU por clase:", iou_por_clase(mapa1, mapa1))

    # Figura rápida
    salida = Path("outputs")
    salida.mkdir(exist_ok=True)
    fig, ejes = plt.subplots(1, 2, figsize=(8, 4))
    for eje, mapa, titulo in zip(ejes, (mapa1, mapa2), (FECHA_1, FECHA_2)):
        eje.imshow(mapa, cmap="tab10", vmin=0, vmax=9)
        eje.set_title(titulo)
        eje.axis("off")
    fig.suptitle("Mapas semánticos: " + ", ".join(CLASES.values()))
    fig.savefig(salida / "mapas.png", dpi=120, bbox_inches="tight")
    print(f"Figura guardada en {salida / 'mapas.png'}")


if __name__ == "__main__":
    main()
