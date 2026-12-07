# Territory Analyzer

Analizador de territorio mediante imágenes satelitales Sentinel-2. A partir de imágenes de una misma zona en distintas fechas, el sistema:

1. **Reconoce** el tipo de terreno (agua, vegetación, cultivo, suelo desnudo, edificado) a partir de color, índices espectrales, forma y textura.
2. **Compara** dos fechas y describe el cambio como una transición de clase (por ejemplo, cultivo → edificado), con su superficie en hectáreas.
3. *(Extensión)* **Analiza series temporales**: tasas de cambio, distinción entre ciclos estacionales y cambios permanentes, y detección de anomalías.

Se emplean técnicas clásicas de análisis de imágenes (OpenCV, NumPy, scikit-image), sin aprendizaje automático. El proyecto se desarrolla en la asignatura *Fundamentos de Análisis de Imágenes* (UPM). La zona de estudio principal es Alcalá de Henares.

## Puesta en marcha

Se requiere [uv](https://docs.astral.sh/uv/) y Git.

```bash
git clone https://github.com/Martin-Kugler/image-analysis
cd territory-analysis
uv sync            # instala las dependencias
uv run main.py     # ejecuta el pipeline completo
uv add <paquete>   # añade una dependencia (se debe incluir pyproject.toml y uv.lock en el commit)
```

Actualmente el pipeline se ejecuta con datos sintéticos; cada rol sustituye progresivamente su parte por la implementación real. Los notebooks de `notebooks/` se abren desde VS Code o con `uv run jupyter lab` (previa instalación con `uv add --dev jupyterlab`).

## Estructura del repositorio

```
main.py                    # punto de entrada: datos → reconocimiento → cambios → evaluación
src/territory/             # paquete de Python con todo el código
├── common.py              # clases y formato de datos compartidos
├── data/                  # Rol 1: descarga, carga, nubes, registro
├── recognition/           # Rol 2: índices, segmentación, clasificación
├── change/                # Rol 3: comparación, transiciones, serie temporal
└── evaluation/            # Rol 4: métricas y figuras
notebooks/                 # un notebook por rol para experimentar
data/sample/               # imágenes pequeñas de prueba (se versionan)
data/reference/            # etiquetas de referencia para evaluar
docs/                      # diseño y memoria
outputs/                   # resultados generados (no se versionan)
```

## Roles

| Rol | Carpeta | Responsabilidad |
|---|---|---|
| 1. Datos | `src/territory/data/` | Sentinel-2, recortes, máscara de nubes, alineación entre fechas |
| 2. Reconocimiento | `src/territory/recognition/` | Índices espectrales, forma, textura, clasificación |
| 3. Cambios | `src/territory/change/` | Comparación de mapas, transiciones, hectáreas, serie temporal |
| 4. Evaluación | `src/territory/evaluation/` y `main.py` | Métricas, referencia, integración y memoria |

Cada persona modifica únicamente su carpeta y su notebook, lo que reduce los conflictos.

## Acuerdo de datos entre roles

Definido en `src/territory/common.py`; cualquier cambio debe consensuarse previamente.

- **Imagen**: array de NumPy `(alto, ancho, 5)` con valores entre 0 y 1. Bandas: azul, verde, rojo, infrarrojo cercano (NIR) y SWIR.
- **Mapa semántico**: array de NumPy `(alto, ancho)` de enteros, donde cada valor es una clave del diccionario `CLASES`.

## Flujo de trabajo

La rama `main` contiene siempre una versión funcional y no se modifica directamente. Cada cambio se realiza en una rama propia y se incorpora mediante *pull request* (PR).

```bash
git switch main && git pull                 # 1. actualizar main
git switch -c rol2/indices-espectrales      # 2. crear una rama (rolN/descripcion-corta)
# ... trabajar y comprobar que `uv run main.py` funciona ...
git add . && git commit -m "Añade NDVI"     # 3. guardar los cambios
git push -u origin rol2/indices-espectrales # 4. subir la rama
```

5. En GitHub, abrir un *pull request* hacia `main` (botón *Compare & pull request*).
6. Revisar en la pestaña *Files changed* que solo aparecen los cambios previstos.
7. Fusionar con *Merge* y eliminar la rama.

Antes de fusionar se comprueba que `uv run main.py` se ejecuta sin errores. Los cambios en `common.py` se consultan previamente con el resto del equipo.

## Convenciones

- Cada persona trabaja en su carpeta y su notebook.
- Los notebooks sirven para explorar; el código que funciona se traslada a `src/` como función.
- Los datos pesados (`data/raw/`, `data/processed/`) no se suben al repositorio.
