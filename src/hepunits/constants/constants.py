# Licensed under a 3-clause BSD style license, see LICENSE.
"""
Physical and other handy constants
==================================

This module `hepunits.constants` contains 2 sorts of constants:

  * Physical constants.
  * Common and/or handy constants.

All physical constants are computed in the HEP System of Units
as defined in the `hepunits.units` module.
They are defined as exact, with values taken from CODATA 2022 ([CODATA2022]_),
adopted by the PDG ([PDG2026]_):

  * Avogadro constant
  * Boltzmann constant
  * Elementary charge (e_SI, defined in `hepunits.units` module)
  * Planck constant
  * Speed of light in vacuum
  * Standard acceleration of gravity
  * Standard atmosphere (atm, defined in `hepunits.units` module)
  * Standard-state pressure

Typical use case::

    >>> from hepunits.constants import c_light
    >>> from hepunits.units     import picosecond, micrometer
    >>> tau_Bs = 1.5 * picosecond    # a particle lifetime, say the Bs meson's
    >>> ctau_Bs = c_light * tau_Bs   # ctau of the particle, ~450 microns
    >>> print(ctau_Bs)               # result in HEP units, so mm ;-)
    0.449688687
    >>> print(ctau_Bs / micrometer)  # result in micrometers
    449.688687

**References**

.. [CODATA2022] https://physics.nist.gov/Constants.
.. [PDG2026] https://pdg.lbl.gov/2026/reviews/rpp2026-rev-phys-constants.pdf.
"""

# -----------------------------------------------------------------------------
# Import statements
# -----------------------------------------------------------------------------

from math import pi

from ..units.units import J, K, Pa, e_SI, eplus, eV, m, mol, s

__all__ = (
    "Avogadro",
    "J",
    "K",
    "Pa",
    "c_light",
    "c_light_sq",
    "eV",
    "e_SI",
    "e_sq",
    "eminus",
    "eplus",
    "g_gravity",
    "h_Planck",
    "half_pi",
    "hbar",
    "hbar_Planck",
    "hbarc",
    "hbarc_sq",
    "k_Boltzmann",
    "m",
    "mol",
    "pi",
    "pi_sq",
    "s",
    "ssp",
    "two_pi",
)


# -----------------------------------------------------------------------------
# Mathematical constants
# -----------------------------------------------------------------------------

two_pi = 2 * pi
half_pi = pi / 2
pi_sq = pi * pi

# -----------------------------------------------------------------------------
# Physical constants
# -----------------------------------------------------------------------------

# Speed of light in vacuum
c_light = 299792458 * m / s
c_light_sq = c_light * c_light

# Electron charge
eminus = -eplus  # electron charge
e_sq = eplus * eplus

# Avogadro constant
Avogadro = 6.02214076e23 / mol

# Planck constant
# h_Planck = 6.62607015e-34 * J * s
# Simplify the units to avoid floating errors, using J = eV / e_SI,
# noticing also that eV * s = 1000.0 to rearrange
h_Planck = 6.62607015e-34 * eV * s / e_SI

hbar_Planck = h_Planck / two_pi
hbar = hbar_Planck

hbarc = hbar_Planck * c_light

hbarc_sq = hbarc * hbarc

# Boltzmann constant
k_Boltzmann = 1.380649e-23 * J / K

# Standard acceleration of gravity
g_gravity = 9.80665 * m / s**2

# Standard-state pressure
ssp = 1.0e5 * Pa  # = 1 bar


def __dir__() -> list[str]:
    return list(__all__)
