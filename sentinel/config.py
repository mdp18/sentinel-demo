import functools
from pathlib import Path

import yaml

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.yaml"


@functools.lru_cache(maxsize=1)
def load_config():
    with open(CONFIG_PATH) as fh:
        return yaml.safe_load(fh)
