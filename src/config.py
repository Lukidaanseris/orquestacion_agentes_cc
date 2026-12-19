"""Configuración compartida por todos los notebooks."""

from pathlib import Path

DATASET_ID = "JetBrains-Research/SWE-TaskFlow-SWE-Bench-Pro-Trajectories"
# Commit fijo del dataset en Hugging Face: todo el equipo consulta exactamente los mismos datos.
DATASET_REVISION = "a5ec6ad8428715a689ee62cf7cef82334773c958"

SEED = 42

# Carpeta compartida en Google Drive, agregada a "Mi unidad" como acceso directo.
DRIVE_DIR = Path("/content/drive/MyDrive/orquestacion_agentes_cc")
DATA_DIR = DRIVE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
INTERIM_DIR = DATA_DIR / "interim"
PROCESSED_DIR = DATA_DIR / "processed"
EXTERNAL_DIR = DATA_DIR / "external"
