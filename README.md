# Territory Analyzer

Analizador de territorio con imágenes satelitales (Sentinel-2). Dadas imágenes de una zona en varias fechas, el sistema:

1. **Reconoce** qué hay en el terreno (agua, vegetación, cultivo, suelo desnudo, edificado) usando color, índices espectrales, forma y textura.
2. **Compara** dos fechas y explica el cambio como transición de clase (p. ej. cultivo → edificado).
3. *(Extensión)* **Serie temporal**: tasas de cambio, ciclos estacionales vs. cambios permanentes y anomalías.

Técnicas clásicas de análisis de imágenes (OpenCV, NumPy, scikit-image). Proyecto de *Fundamentos de Análisis de Imágenes* (UPM). Zona principal: Alcalá de Henares.

## Empezar

Necesitas [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Martin-Kugler/image-analysis
cd image-analysis
uv sync            # instala todo
uv run main.py     # ejecuta el pipeline (de momento con datos falsos)
uv add <librería>  # añadir una dependencia (y haced commit de pyproject.toml y uv.lock)
```

Para los notebooks: abre `notebooks/` en VS Code o ejecuta `uv run jupyter lab` tras `uv add --dev jupyterlab`.

## Cómo está organizado

```
main.py                  # une todo: datos -> reconocimiento -> cambios -> evaluación
src/territory/
├── common.py            # clases y formato de datos (Rol 4; avisar antes de tocar)
├── data/                # ROL 1: descarga, carga, nubes, registro
├── recognition/         # ROL 2: índices, segmentación, clasificación
├── change/              # ROL 3: comparación, transiciones, serie temporal
└── evaluation/          # ROL 4: métricas y figuras
notebooks/               # un notebook por rol para experimentar
data/muestra/            # imágenes pequeñas de prueba (se suben al repo)
data/referencia/         # etiquetas para evaluar
docs/                    # diseño y memoria
outputs/                 # resultados generados (no se suben)
```

## Roles

| Rol | Carpeta | Qué hace |
|---|---|---|
| 1. Datos | `src/territory/data/` | Sentinel-2, recortes, nubes, alineación |
| 2. Reconocimiento | `src/territory/recognition/` | Índices, forma, textura, clasificación |
| 3. Cambios | `src/territory/change/` | Comparar mapas, transiciones, hectáreas, serie temporal |
| 4. Evaluación | `src/territory/evaluation/` + `main.py` | Métricas, referencia, integración, memoria |

## Reglas de trabajo

- Cada uno edita **solo su carpeta** y su notebook. Así casi no hay conflictos.
- Acuerdo entre roles (`common.py`): una **imagen** es un array `(alto, ancho, 5)` con valores 0-1 y un **mapa** es un array `(alto, ancho)` de enteros, cada uno una clave de `CLASES`.
- Los notebooks son para explorar. Lo que funciona se pasa a `src/` como función.
- Antes de empezar: `git pull`. Al acabar: `git add . && git commit -m "..." && git push`.
- Una tarea = un Issue pequeño con nombre y fecha.

## Estado

Esqueleto funcional con datos sintéticos: `uv run main.py` corre de principio a fin. Cada rol va sustituyendo su parte por la real.
