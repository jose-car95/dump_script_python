# Project Dump Script

Conjunto de scripts en Python que recorren un proyecto de forma recursiva y vuelcan el contenido de todos sus archivos en un único fichero `output_content.txt`. Permite excluir carpetas para reducir ruido.

Es especialmente útil para **preparar el contexto de un proyecto y compartirlo con un LLM** (por ejemplo, pegar todo el código relevante en una sola conversación) sin tener que copiar archivo por archivo.

## Requisitos

- Python 3
- Sin dependencias externas (solo la librería estándar: `os` y `argparse`)

## Uso

Ambos scripts aceptan los mismos argumentos:

| Argumento   | Obligatorio | Descripción                                  |
|-------------|-------------|----------------------------------------------|
| `--input`   | Sí          | Ruta del proyecto que se quiere volcar       |
| `--exclude` | No          | Carpeta(s) a excluir del recorrido           |

El resultado se escribe siempre como `output_content.txt` en el **directorio de trabajo actual** desde el que se ejecuta el script.

### `project_dump_script.py` (v1)

Excluye **una sola carpeta** (por su nombre):

```bash
python3 project_dump_script.py --input=mi_proyecto --exclude=node_modules
```

### `project_dump_script_v2.py` (v2)

Excluye **varias carpetas** indicando sus nombres separados por comas:

```bash
python3 project_dump_script_v2.py --input=mi_proyecto --exclude="__pycache__,.git,.venv,docs"
```

> La diferencia clave entre ambas versiones es el manejo de `--exclude`: la v1 admite un único nombre de carpeta, mientras que la v2 admite una lista separada por comas.

## Ejemplo de ejecución

El script `content_resorver.sh` muestra un uso típico de la v2:

```bash
#!/bin/bash

python3 project_dump_script_v2.py --input=a_maze_ing --exclude="__pycache__,.git,.venv,docs"
```

Esto recorre el proyecto `a_maze_ing` ignorando las carpetas `__pycache__`, `.git`, `.venv` y `docs`, y genera el `output_content.txt` correspondiente.

## Formato del archivo de salida

Cada archivo encontrado se escribe en `output_content.txt` con su ruta relativa (respecto a `--input`) entre corchetes, seguida de su contenido y de un separador `---`:

```
[ruta/relativa/archivo.py]:
<contenido del archivo>
---
[otra/ruta/fichero.txt]:
<contenido del archivo>
---
```

Notas sobre el comportamiento:

- La lectura se hace con codificación UTF-8 e ignorando errores de codificación.
- Los archivos que no se puedan leer se omiten silenciosamente, sin interrumpir el proceso.

## Nota

`output_content.txt` es un **artefacto generado** por los scripts y no forma parte del código fuente. Está incluido en `.gitignore` y no debe versionarse.
