import os, json
from pathlib import Path
class Gallery:
    def __init__(self, path="gallery"):
        self.path = Path(path)
        self.path.mkdir(exist_ok=True)
    def save(self, img_bytes, prompt, metadata=None):
        idx = len(list(self.path.glob("*.png")))
        fpath = self.path / f"{idx:04d}.png"
        fpath.write_bytes(img_bytes)
        meta = {"prompt": prompt, **(metadata or {})}
        (self.path / f"{idx:04d}.json").write_text(json.dumps(meta))
        return fpath
