# pplab

`pplab` provides standalone Python lab programs for machine learning and
search algorithms.

```python
import pplab

print(pplab.list())
print(pplab.funs())
pplab.text("a_star.py")
saved_path = pplab.download("a_star.py")
```

`funs()` returns a mapping of the available public functions to short
descriptions.

`text(filename)` prints the bundled source code, preserving its indentation.

`download(filename, directory=".")` copies a program bundled with the
installed package into the destination directory and returns its path. It
raises `ValueError` if the filename is not one of the files returned by
`pplab.list()`.

The bundled programs are `a_star.py`, `alpha_beta.py`, `hillClimb.py`,
`kmeans.py`, `knn.py`, `logistic_regression.py`, `naive_bayes.py`, and
`tic_tac_toe.py`.
