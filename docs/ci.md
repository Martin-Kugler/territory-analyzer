# Guía de integración continua (CI)

## ¿Qué es?

La **integración continua** consiste en comprobar de forma automática, cada vez que alguien propone un cambio, que el proyecto sigue funcionando. Así los errores se detectan antes de llegar a `main`, y el trabajo de cuatro personas se une sin sorpresas.

En este proyecto la comprobación es sencilla: un servidor de GitHub instala las dependencias y ejecuta `uv run main.py`. Si el programa falla, el cambio se marca con una ✗ roja y no debería fusionarse.

## Cómo funciona

1. Una persona sube su rama y abre un *pull request* (PR).
2. GitHub Actions ejecuta automáticamente el fichero [`.github/workflows/ci.yml`](../.github/workflows/ci.yml).
3. El resultado aparece en la parte inferior del PR: ✓ verde (correcto) o ✗ roja (error).
4. Si hay error, se abre el detalle (*Details*), se corrige en la misma rama y se hace otro `git push`: la comprobación se repite sola.
5. Con la ✓ verde y la aprobación de un compañero, se fusiona el PR.

## Qué conlleva para el equipo

- Antes de subir, se ejecuta `uv run main.py` en local: si falla allí, fallará en CI.
- Si se añade una librería, se usa `uv add` para que `pyproject.toml` y `uv.lock` se actualicen; de lo contrario, CI no la encontrará.
- Un PR pequeño se revisa más rápido y entra en conflicto menos veces.
- Cuando CI falla, se corrige antes de continuar con otra tarea.

## Configuración única en GitHub (la realiza quien administra el repositorio)

Para que `main` quede protegida:

1. *Settings* → *Branches* → *Add branch ruleset* (o *Add classic branch protection rule*).
2. Rama objetivo: `main`.
3. Activar *Require a pull request before merging* y, dentro, solicitar **1 aprobación**.
4. Activar *Require status checks to pass* y seleccionar la comprobación `run` (aparece tras la primera ejecución de CI).
5. Guardar.

A partir de ese momento no es posible subir directamente a `main` ni fusionar un PR con CI en rojo.

## Ampliaciones posibles

Cuando el proyecto crezca se pueden añadir a `ci.yml` pruebas automáticas (`pytest`) y un formateador de código (`ruff`).
