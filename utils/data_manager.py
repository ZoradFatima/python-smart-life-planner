
import json
from pathlib import Path
class DataManager:
    def __init__(self, path): self.path = Path(path)
    def load(self, default=None):
        if default is None: default = []
        try:
            if not self.path.exists() or self.path.stat().st_size == 0: return default
            with self.path.open(encoding="utf-8") as f: return json.load(f)
        except (OSError, json.JSONDecodeError): return default
    def save(self, data):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix(self.path.suffix + ".tmp")
        with temp.open("w", encoding="utf-8") as f: json.dump(data, f, indent=2, ensure_ascii=False)
        temp.replace(self.path)
