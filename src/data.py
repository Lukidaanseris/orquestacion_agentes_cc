"""Acceso remoto al dataset de Hugging Face con DuckDB, sin descargarlo."""

import os

import duckdb
import pandas as pd

from src.config import DATASET_ID, DATASET_REVISION

PARQUET_GLOB = f"hf://datasets/{DATASET_ID}@{DATASET_REVISION}/data/*/*.parquet"

# Columnas ligeras: excluyen messages, submission y agent_config, que ocupan casi todo el peso.
LIGHT_COLUMNS = (
    "condition",
    "model",
    "model_name",
    "provider",
    "run",
    "instance_id",
    "trial_name",
    "status",
    "reward",
    "resolved",
    "exception_type",
    "exit_status",
    "cost_usd",
    "cost_source",
    "input_tokens",
    "cached_input_tokens",
    "output_tokens",
    "api_calls",
    "n_messages",
    "started_at",
    "finished_at",
)


def connect() -> duckdb.DuckDBPyConnection:
    """Abre una conexión con la vista `runs` sobre los 36 archivos Parquet remotos.

    Sin token, Hugging Face limita las peticiones anónimas (HTTP 429). Si la variable de
    entorno HF_TOKEN está definida, las consultas se autentican con ella.
    """
    con = duckdb.connect()
    con.sql("SET http_retries = 8")
    con.sql("SET http_retry_wait_ms = 1000")
    hf_token = os.environ.get("HF_TOKEN")
    if hf_token:
        escaped_token = hf_token.replace("'", "''")
        con.sql(f"CREATE SECRET hf_token (TYPE huggingface, TOKEN '{escaped_token}')")
    con.sql(f"CREATE VIEW runs AS SELECT * FROM read_parquet('{PARQUET_GLOB}')")
    return con


def load_light_runs(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    """Devuelve las 25,200 ejecuciones con las columnas ligeras."""
    return con.sql(f"SELECT {', '.join(LIGHT_COLUMNS)} FROM runs").df()
