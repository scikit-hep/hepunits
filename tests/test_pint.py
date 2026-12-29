# Licensed under a 3-clause BSD style license, see LICENSE.
"""
Tests for the hepunits.pint module.
"""

import pint
import pytest
from pytest import approx

import hepunits
from hepunits.pint import from_clhep, to_clhep


def test_pint_constants():
    ureg = pint.UnitRegistry()

    # The 7 SI defining constants fix the relationship between all base units
    pint_c = to_clhep(1 * ureg.speed_of_light)
    assert pint_c == approx(hepunits.c_light, rel=1e-15)
    pint_h = to_clhep(1 * ureg.planck_constant)
    assert pint_h == approx(hepunits.h_Planck, rel=1e-15)
    pint_e = to_clhep(1 * ureg.elementary_charge)
    assert pint_e == approx(1.0, rel=1e-15)
    pint_k = to_clhep(1 * ureg.boltzmann_constant)
    assert pint_k == approx(hepunits.k_Boltzmann, rel=1e-15)
    pint_NA = to_clhep(1 * ureg.avogadro_constant)
    assert pint_NA == approx(hepunits.Avogadro, rel=1e-15)
    pint_Kcd = to_clhep(683 * ureg.lumen / ureg.watt)
    assert pint_Kcd == approx(683 * hepunits.lumen / hepunits.watt, rel=1e-15)


def test_pint_roundtrip():
    ureg = pint.UnitRegistry()

    assert to_clhep(3 * ureg.mm) == approx(3.0)
    assert to_clhep(3 * ureg.cm) == approx(30.0)
    assert to_clhep(2 * ureg.ohm) == approx(2.0 * hepunits.ohm)
    assert to_clhep(ureg.coulomb) == approx(hepunits.coulomb)

    assert from_clhep(hepunits.c_light, ureg.meter / ureg.second).m == approx(
        (1.0 * ureg.c).to(ureg.meter / ureg.second).m, rel=1e-15
    )
    assert from_clhep(hepunits.tesla, ureg.tesla).m == approx(
        (1 * ureg.tesla).m, rel=1e-15
    )

    assert to_clhep(300 * ureg.kelvin) == approx(300 * hepunits.kelvin)
    assert to_clhep(2 * ureg.mol) == approx(2 * hepunits.mol)
    assert to_clhep(ureg.candela) == approx(hepunits.candela)
    assert to_clhep(3 * ureg.lux) == approx(3 * hepunits.lux)
    assert to_clhep(1 * ureg.molar_gas_constant) == approx(
        hepunits.k_Boltzmann * hepunits.Avogadro, rel=1e-15
    )
    assert from_clhep(300 * hepunits.kelvin, ureg.kelvin).m == approx(300.0)


@pytest.mark.parametrize(
    "name",
    [
        "gauss",
        "oersted",
        "maxwell",
        "franklin",
        "statcoulomb",
        "statampere",
        "stattesla",
        "statvolt",
        "statweber",
    ],
)
def test_gaussian_units_are_refused(name):
    ureg = pint.UnitRegistry()
    with pytest.raises(ValueError, match="Unsupported fractional exponent"):
        to_clhep(ureg.Unit(name))


def test_unsupported_dimension():
    ureg = pint.UnitRegistry()
    ureg.define("widget = [widgets]")
    with pytest.raises(ValueError, match="Unsupported dimension"):
        to_clhep(1 * ureg.widget)


def test_consistent_registry():
    ureg = pint.UnitRegistry()

    a = 1 * hepunits.mm
    b = 3 * ureg.nanosecond
    assert a * to_clhep(b) == 3 * hepunits.mm * hepunits.nanosecond
    assert from_clhep(a, ureg.mm) * b == 3 * ureg.mm * ureg.nanosecond
