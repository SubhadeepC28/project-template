from pathlib import Path
import sys

root_path = Path(__file__).resolve().parents[1]
sys.path.append(str(root_path / "src"))