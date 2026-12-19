# Datos

Los datos no se suben a GitHub.

- **Originales:** se consultan directamente en Hugging Face con DuckDB (`src/data.py`), en la versión fija `DATASET_REVISION` de `src/config.py`. Nadie los descarga.
- **Intermedios y procesados:** viven en la carpeta compartida de Google Drive `orquestacion_agentes_cc/data/`, con las mismas subcarpetas que este directorio.

| Carpeta | Contenido |
|---|---|
| `raw/` | Copias sin modificar, solo si alguna vez hace falta trabajar sin conexión |
| `interim/` | Resultados parciales de un notebook que consume el siguiente |
| `processed/` | Datos listos para entrenar los modelos |
| `external/` | Datos de fuentes complementarias |

## Archivos y responsables

Cada archivo lo escribe un solo notebook. Al agregar uno nuevo, regístrenlo aquí en el mismo PR.

| Archivo | Lo genera | Lo usan |
|---|---|---|
| `interim/runs_light.parquet` | `01_data_loading_quality` | 02, 03, 04 |
| `interim/message_features.parquet` | `03_feature_engineering` | 04 |
| `processed/train.parquet`, `processed/test.parquet` | `04_transformation_validation` | Modelos A, B y C |
