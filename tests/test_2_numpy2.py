"""
Regression tests for NumPy 2.x / Python 3.12+ compatibility.
"""

import subprocess
import sys

import numpy as np
import pytest

import litho1pt0 as litho


def test_import_without_pkg_resources_or_distutils():
    # Both are gone from modern environments (setuptools>=81, Python 3.12).
    code = (
        "import sys; sys.modules['pkg_resources'] = None; sys.modules['distutils'] = None; "
        "import litho1pt0, litho1pt0.documentation"
    )
    subprocess.run([sys.executable, "-c", code], check=True)


def test_crust_type_at_arrays():
    # used np.int, removed in NumPy 1.24
    lats = np.array([-30.0, 0.0, 45.0, 60.0])
    lons = np.array([135.0, -150.0, 10.0, 260.0])
    t = litho.crust_type_at(lat=lats, lon=lons)
    assert t.shape == lats.shape
    assert np.all((t >= 0) & (t < len(litho.c1_region_descriptor)))


@pytest.mark.parametrize("quantity", ["DENSITY", "VP", "VS"])
def test_depth_profile_matches_point_query(quantity):
    # property_on_depth_profile assigned length-1 arrays into scalar slots,
    # an error from NumPy 2.5. Check it against the independent, vectorised
    # point query at the same location.
    lat, lon = -35.0, 149.0
    depths = np.array([1.0, 10.0, 30.0, 50.0, 100.0, 200.0])

    layers, profile = litho.property_on_depth_profile(lat, lon, depths, quantity)

    lats = np.full_like(depths, lat)
    lons = np.full_like(depths, lon)
    layers2, points = litho.property_at_lat_lon_depth_points(lats, lons, depths, quantity)

    assert profile.shape == depths.shape
    np.testing.assert_array_equal(layers, layers2)
    np.testing.assert_allclose(profile, points)
    assert np.all(profile[depths < 200] > 0)


def test_install_documentation(tmp_path):
    dest = tmp_path / "nb"
    litho.documentation.install_documentation(path=str(dest))
    assert any(dest.rglob("*.ipynb"))
    # a second install into an existing directory must not fail
    litho.documentation.install_documentation(path=str(dest))
