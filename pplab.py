from pathlib import Path
import shutil
from typing import List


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


def download(filename: str, directory: str = ".") -> Path:
    """Copy a bundled lab program into directory and return its path."""
    if filename not in _FILES:
        raise ValueError(
            "Unknown filename. Available files: " + ", ".join(_FILES)
        )

    source = Path(__file__).resolve().parent / filename
    destination = Path(directory)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / filename
    shutil.copy2(source, target)
    return target
