import os
from pathlib import Path
import yaml

def load_config(path: str | Path) -> dict:
    with open(path) as f:
        return yaml.safe_load(f)

def get_env(key: str, default: str | None = None) -> str:
    val = os.environ.get(key, default)
    if val is None:
        raise RuntimeError(f"Environment variable {key} is not set")
    return val