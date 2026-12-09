# litho1pt0 changelog

## 1.6.0

- NumPy 2.x and Python 3.12+ support: replace `np.int`, fix
  `property_on_depth_profile` assigning length-1 arrays into scalar slots
  (an error from NumPy 2.5), and drop `pkg_resources` / `distutils` in favour
  of `importlib.resources` / `shutil`.
- Packaging moved from `setup.py` to `pyproject.toml`; requires Python >= 3.10.
- CI replaced: tests against the PyPI `stripy` (NumPy 1.x) and a NumPy-2
  source build of `stripy`; releases publish to PyPI via trusted publishing.
  The legacy Python 2.7 / Anaconda-channel workflows and conda recipe are removed.
- Example notebooks updated for NumPy 2.x and Matplotlib 3.9.
