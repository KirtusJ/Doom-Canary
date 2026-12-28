"""Assemble Canary source in definition order and check the resulting module."""
from pathlib import Path
import os
import subprocess

root = Path(__file__).resolve().parents[1]
cli = os.environ.get("CANARY", "canary")
engine = sorted((root / "engine").glob("*.rows"))
game = sorted((root / "game").glob("*.rows"))
sources = engine[:2] + game + engine[2:]
content = "\n".join(p.read_text(encoding="utf-8-sig") for p in sources)
(root / "engine.txt").write_bytes((content + "\n").encode())
subprocess.run([cli, "make", "engine.txt", "-o", "engine.canary"], cwd=root, check=True)
subprocess.run([cli, "check", "engine.canary"], cwd=root, check=True)
