"""Partición train/test compartida por todos los modelos."""

import numpy as np
import pandas as pd

from src.config import SEED


def split_by_instance(instance_ids: pd.Series, test_size: float = 0.2) -> pd.Series:
    """Asigna 'train' o 'test' por tarea.

    Todas las ejecuciones de una misma tarea (configuraciones, modelos y repeticiones)
    caen del mismo lado, para evitar fuga de información entre entrenamiento y prueba.
    """
    unique_ids = np.sort(instance_ids.unique())
    rng = np.random.default_rng(SEED)
    n_test = int(len(unique_ids) * test_size)
    test_ids = set(rng.choice(unique_ids, size=n_test, replace=False))
    return instance_ids.map(lambda instance_id: "test" if instance_id in test_ids else "train")
