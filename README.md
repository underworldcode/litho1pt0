# Litho1pt0


`litho1pt0` is a python interface to the _crust 1.0_ dataset and the lithospheric part of the _litho 1.0_ dataset (Laske et al, 2013 and Pasyanos et al, 2014) which both requires and demonstrates the triangulation / searching and interpolation on the sphere that is provided by `stripy`.


## Navigation / Notebooks



```bash
   python -c 'import litho1pt0; litho1pt0.documentation.install_documentation(path="Notebooks")'
```

The first three notebooks are an introduction to `litho1pt0` 
the next two worked examples show how to search, interpolate and plot with the help of `stripy` routines.
`stripy` is a dependency.

  - [Ex1-Litho1Layers.ipynb](litho1pt0/Notebooks/litho1pt0/Ex1-Litho1Layers.ipynb)
  - [Ex2-Litho1Properties.ipynb](litho1pt0/Notebooks/litho1pt0/Ex2-Litho1Properties.ipynb)
  - [Ex3-CrustalRegionalisation.ipynb](litho1pt0/Notebooks/litho1pt0/Ex3-CrustalRegionalisation.ipynb)
  - [WorkEx1-CratonAverageProperties.ipynb](litho1pt0/Notebooks/litho1pt0/WorkEx1-CratonAverageProperties.ipynb)
  - [WorkEx2-OceanDepthAge.ipynb](litho1pt0/Notebooks/litho1pt0/WorkEx2-OceanDepthAge.ipynb)


## Installation

```bash
pip install litho1pt0
```

This pulls in `numpy` and `stripy`. `litho1pt0` itself is pure Python
(Python 3.10 or newer); the compiled code lives in `stripy`.

`stripy` wheels up to 2.3.3 on PyPI were built against NumPy 1.x. With those,
use `pip install "numpy<2" litho1pt0`, or install a NumPy-2 build of `stripy`
(2.3.4 or newer, or from conda-forge).

The example notebooks also use `matplotlib`, `cartopy`, `scipy` and `xarray`.

### Documentation

Automatically populated to [underworldcode.github.io/litho1pt0](https://underworldcode.github.io/litho1pt0)




