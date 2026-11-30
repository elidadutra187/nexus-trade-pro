"""Offline simulation tests. No broker login or market-data connection."""
import subprocess
import sys
from pathlib import Path
if __name__ == "__main__":
    root=Path(__file__).resolve().parents[1]
    raise SystemExit(subprocess.call([sys.executable,"-m","unittest","discover","-s","tests","-v"],cwd=root))
