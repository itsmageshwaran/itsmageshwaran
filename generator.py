"""Compatibility entry point for the Developer Terminal graphics."""
from pathlib import Path
import subprocess
if __name__ == "__main__":
    subprocess.run(["node", "scripts/generate-terminal.mjs"], cwd=Path(__file__).resolve().parent, check=True)
