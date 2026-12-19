# Orquestación de agentes

Análisis de trayectorias de agentes autónomos para un sistema de orquestación multiagente con tres módulos:

| Módulo | Propósito |
|---|---|
| A. Predicción de fallos | Estimar la probabilidad de que una ejecución falle |
| B. Recuperación adaptativa | Decidir cuándo reintentar, reasignar o cambiar de agente |
| C. Optimización | Mejorar la distribución de tareas, el tiempo y el costo |

Dataset: [SWE-TaskFlow-SWE-Bench-Pro-Trajectories](https://huggingface.co/datasets/JetBrains-Research/SWE-TaskFlow-SWE-Bench-Pro-Trajectories) (JetBrains Research, 25,200 ejecuciones, 6.27 GB).

## Estructura

```
├── data/                  # Solo estructura; los datos viven en Hugging Face y Drive (ver data/README.md)
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── external/
├── notebooks/
│   ├── 01_data_loading_quality.ipynb       # 1–5: setup, carga, inspección, calidad, limpieza
│   ├── 02_eda.ipynb                        # 6: análisis exploratorio
│   ├── 03_feature_engineering.ipynb        # 7: características de las trayectorias
│   └── 04_transformation_validation.ipynb  # 8–10: transformación, validación, exportación
├── src/
│   ├── config.py          # Versión del dataset, rutas, semilla
│   ├── data.py            # Conexión DuckDB a Hugging Face
│   └── splits.py          # Partición train/test por instance_id
├── models/                # Modelos entrenados (ignorados por Git)
├── reports/figures/       # Figuras y tablas finales
└── requirements.txt
```

## Puesta en marcha

1. El dueño del proyecto crea en Google Drive la carpeta `orquestacion_agentes_cc/data/` con las subcarpetas `raw`, `interim`, `processed` y `external`, y la comparte con el equipo como Editor.
2. Cada colaborador la agrega a su Drive con **Agregar acceso directo a Mi unidad**, en la raíz de "Mi unidad". Así la ruta es `/content/drive/MyDrive/orquestacion_agentes_cc` para todos.
3. Abre un notebook en Colab y ejecuta la celda **Environment Setup**: monta Drive, clona el repositorio en la rama indicada e instala `requirements.txt`.

### Token de Hugging Face

El dataset es público, pero DuckDB lo lee con miles de peticiones HTTP pequeñas y Hugging Face corta las anónimas con `HTTP 429 Too Many Requests`. Cada colaborador debe:

1. Crear una cuenta gratuita y un token de tipo **Read** en <https://huggingface.co/settings/tokens>.
2. En Colab, abrir **Secrets** (ícono de llave), crear `HF_TOKEN` con ese valor y darle acceso al notebook.

La celda de setup lo carga sola. Nunca escriban el token en el notebook ni en el repositorio.

Solo `01_data_loading_quality` (tabla ligera) y `03_feature_engineering` (`messages`) consultan Hugging Face; el resto lee los Parquet ya guardados en Drive.

## Forma de trabajo

1. Toda tarea empieza como un **Issue** con un responsable.
2. Rama corta desde `main`: `feat/eda-costos`, `fix/fechas-utc`, `docs/data-readme`.
3. Abre el notebook en Colab desde tu rama:
   `https://colab.research.google.com/github/Lukidaanseris/orquestacion_agentes_cc/blob/<rama>/notebooks/<notebook>.ipynb`
   y cambia `BRANCH` en la celda de setup por el nombre de tu rama.
4. Guarda con **Archivo → Guardar una copia en GitHub**, eligiendo tu rama.
5. Abre un Pull Request con `Closes #<n>`. Otro miembro lo revisa; con el CI en verde se fusiona con squash.

### Reglas

- **Un responsable por notebook.** Dos personas editando el mismo `.ipynb` generan conflictos que no se pueden resolver a mano.
- **Notebooks sin salidas.** Ya vienen configurados para omitirlas al guardar; el CI rechaza los que las tengan. Las figuras finales se exportan a `reports/figures/`.
- **El código reutilizable va en `src/`**, no copiado entre notebooks.
- **Cada archivo de Drive lo escribe un solo notebook**, registrado en `data/README.md`.
- **Commits y PRs** en formato Conventional Commits: `feat(eda): distribución de costo por modelo`.
- **Nunca** commit directo a `main` ni `push --force` sobre ramas compartidas.

### Validez de los modelos

- Separar train/test por `instance_id` con `src/splits.py`.
- En `qa_tfas_optimized_sol`, 5,340 filas (445 tareas × 4 modelos × 3 ejecuciones) son las mismas ejecuciones que en `split_prompt`; hay que decidir una sola vez cómo tratarlas.
- Excluir `reward`, `resolved` y `status` de las entradas del módulo A.

## Condiciones de uso del dataset

Las ejecuciones contienen salidas de modelos de OpenAI y Google: no deben usarse para desarrollar modelos que compitan con esos proveedores. Los parches no deben entrar al entrenamiento de un modelo que se vaya a evaluar en SWE-Bench Pro o SWE-TaskFlow.
