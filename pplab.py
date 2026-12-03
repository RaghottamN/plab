from pathlib import Path
import shutil
from typing import Dict, List


_FILES = (
    "a_star.py",
    "alpha_beta.py",
    "hillClimb.py",
    "kmeans.py",
    "knn.py",
    "logistic_regression.py",
    "naive_bayes.py",
    "tic_tac_toe.py",
)


def list() -> List[str]:
    """Return the filenames of the available lab programs."""
    return [filename for filename in _FILES]


def funs() -> Dict[str, str]:
    """Return the available public functions and what each one does."""
    return {
        "list": "Return the filenames of the available lab programs.",
        "download": "Copy a bundled lab program into a local directory.",
        "text": "Print a lab program's source code with its indentation.",
    }


def _source_path(filename: str) -> Path:
    if filename not in _FILES:
        raise ValueError(
            "Unknown filename. Available files: " + ", ".join(_FILES)
        )
    return Path(__file__).resolve().parent / filename


def text(filename: str) -> None:
    """Print a bundled lab program's source code, preserving its indentation."""
    print(_source_path(filename).read_text(encoding="utf-8"), end="")


def download(filename: str, directory: str = ".") -> Path:
    """Copy a bundled lab program into directory and return its path."""
    source = _source_path(filename)
    destination = Path(directory)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / filename
    shutil.copy2(source, target)
    return target
