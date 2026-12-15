# Licensed under a 3-clause BSD style license, see LICENSE.

"""
Units in the HEP system of units
================================

This module `hepunits.units` contains 2 submodules for:

  * Base physical units and derived units (`hepunits.units.units`).
  * Commonly-used unit prefixes (`hepunits.units.prefixes`).

All units are provided in the HEP System of Units as defined below.

In HEP the System of Units consists of the base units originally defined by
the [CLHEP]_ project:

    ===================   ================== ======
    Quantity              Name               Symbol
    ===================   ================== ======
    Length                millimeter         mm
    Time                  nanosecond         ns
    Energy                Mega electron Volt MeV
    Positron charge       eplus
    Temperature           kelvin             K
    Amount of substance   mole               mol
    Luminous intensity    candela            cd
    Plane angle           radian             rad
    Solid angle           steradian          sr
    ===================   ================== ======

It is largely based on the International System of Units ([SI]_)

    ===================   ========   ======
    Quantity              Name       Symbol
    ===================   ========   ======
    Length                meter      m
    Time                  second     s
    Mass                  kilogram   kg
    Electric current      ampere     A
    Temperature           kelvin     K
    Amount of substance   mole       mol
    Luminous intensity    candela    cd
    ===================   ========   ======

but augments it with handy definitions, changing the basic length and time
units.

Derived units are units that can be expressed in terms of base units
by means of multiplication and/or division.
Some derived units have historically been given special names and symbols.

Typical use cases::

    >>> # add two quantities with length units and get the result in meters
    >>> from hepunits import units as u
    >>> (1 * u.meter + 5 * u.cm) / u.meter
    1.05
    >>> from hepunits.units import MeV, GeV
    >>> massWindow = 100 * MeV    # define a 100 MeV mass window
    >>> def energy_resolution():
    ...    # returns the energy resolution of 100 MeV
    ...    return 100 * MeV
    ...
    >>> energy_resolution() / GeV # get the energy resolution in GeV
    0.1

**References**

.. [CLHEP] http://proj-clhep.web.cern.ch/proj-clhep/.
.. [SI] http://www.physics.nist.gov/cuu/Units/index.html.
"""

from math import pi as _pi

from . import prefixes as _pre

# --------------------------------------------------------------------
# Units of length
# ---------------
# Base unit
mm = 1.0  # millimeter

millimeter = mm

# Derived units - area and volume
millimeter2 = millimeter * millimeter
millimeter3 = millimeter * millimeter * millimeter

mm2 = millimeter2
mm3 = millimeter3

meter = _pre.kilo * millimeter
meter2 = meter * meter
meter3 = meter * meter * meter

m = meter
m2 = meter2
m3 = meter3

centimeter = _pre.centi * meter
centimeter2 = centimeter * centimeter
centimeter3 = centimeter * centimeter * centimeter

cm = centimeter
cm2 = centimeter2
cm3 = centimeter3

kilometer = _pre.kilo * meter
kilometer2 = kilometer * kilometer
kilometer3 = kilometer * kilometer * kilometer

km = kilometer
km2 = kilometer2
km3 = kilometer3

micrometer = _pre.micro * meter
micron = micrometer

nanometer = _pre.nano * meter

angstrom = 1e-10 * meter

femtometer = _pre.femto * meter
fermi = femtometer

fm = femtometer
fm2 = femtometer * femtometer
fm3 = femtometer * femtometer * femtometer

# Derived units - cross section
barn = 1.0e-28 * meter2

millibarn = _pre.milli * barn
microbarn = _pre.micro * barn
nanobarn = _pre.nano * barn
picobarn = _pre.pico * barn
femtobarn = _pre.femto * barn
attobarn = _pre.atto * barn

b = barn
mb = millibarn
ub = microbarn
nb = nanobarn
pb = picobarn
fb = femtobarn
ab = attobarn

# Derived units - particle accelerator integrated luminosity
invmb = 1.0 / millibarn
invub = 1.0 / microbarn
invnb = 1.0 / nanobarn
invpb = 1.0 / picobarn
invfb = 1.0 / femtobarn
invab = 1.0 / attobarn

# --------------------------------------------------------------------
# Units of time
# --------------------------------------------------------------------
# Base unit
ns = 1.0  # nanosecond

nanosecond = ns

second = _pre.giga * nanosecond
millisecond = _pre.milli * second
microsecond = _pre.micro * second
picosecond = _pre.pico * second
femtosecond = _pre.femto * second
attosecond = _pre.atto * second
zeptosecond = _pre.zepto * second
yoctosecond = _pre.yocto * second

s = second
ms = millisecond
us = microsecond
ps = picosecond
fs = femtosecond
# shortcut "as = attosecond" not possible since "as" is a reserved word ;-)
zs = zeptosecond
ys = yoctosecond

# Derived units - time
minute = 60.0 * second
hour = 60.0 * minute
day = 24.0 * hour
year = 365.25 * day

h = hour
d = day
y = year

# Derived units - frequency (hertz)
Hz = 1.0 / second  # SI derived unit: s^-1

hertz = Hz

kilohertz = _pre.kilo * hertz
megahertz = _pre.mega * hertz
gigahertz = _pre.giga * hertz
terahertz = _pre.tera * hertz

kHz = kilohertz
MHz = megahertz
GHz = gigahertz
THz = terahertz

# --------------------------------------------------------------------
# Units of energy
# --------------------------------------------------------------------
# Base unit
MeV = 1.0  # megaelectronvolt

megaelectronvolt = MeV

electronvolt = _pre.micro * megaelectronvolt

zettaelectronvolt = _pre.zetta * electronvolt
exaelectronvolt = _pre.exa * electronvolt
petaelectronvolt = _pre.peta * electronvolt
teraelectronvolt = _pre.tera * electronvolt
gigaelectronvolt = _pre.giga * electronvolt
kiloelectronvolt = _pre.kilo * electronvolt

ZeV = zettaelectronvolt
EeV = exaelectronvolt
PeV = petaelectronvolt
TeV = teraelectronvolt
GeV = gigaelectronvolt
keV = kiloelectronvolt
eV = electronvolt

electronvolt2 = electronvolt * electronvolt

eV2 = electronvolt2

# --------------------------------------------------------------------
# Units of electric charge
# --------------------------------------------------------------------
# Base unit - positron charge
eplus = 1.0

# Positron charge, value in units of C
e_SI = 1.602176634e-19  # exact value, taken from CODATA 2022

# --------------------------------------------------------------------
# Units of temperature
# --------------------------------------------------------------------
# Base unit
K = 1.0  # kelvin

kelvin = K

# --------------------------------------------------------------------
# Units of amount of substance
# --------------------------------------------------------------------
# Base unit
mol = 1.0

mole = mol

# --------------------------------------------------------------------
# Units of luminous intensity
# --------------------------------------------------------------------
# Base unit
cd = 1.0  # candela

candela = cd

# --------------------------------------------------------------------
# Units of angles
# --------------------------------------------------------------------
# Base units
rad = 1.0  # plane angle
sr = 1.0  # solid angle

radian = rad
steradian = sr

mrad = _pre.milli * rad
milliradian = mrad

degree = (_pi / 180.0) * rad

deg = degree

# --------------------------------------------------------------------
# Derived units of energy
# --------------------------------------------------------------------
# Energy (joule)
J = eV / e_SI  # joule = 6.24151e+12 * MeV

joule = J

gigajoule = _pre.giga * joule
megajoule = _pre.mega * joule
kilojoule = _pre.kilo * joule

GJ = gigajoule
MJ = megajoule
kJ = kilojoule

erg = 1.0e-7 * joule

# Power (watt)
W = J / s  # joule / second

watt = W

gigawatt = _pre.giga * watt
megawatt = _pre.mega * watt
kilowatt = _pre.kilo * watt

GW = gigawatt
MW = megawatt
kW = kilowatt

# Force (newton)
N = joule / meter  # SI derived unit: m * kg * s^-2

newton = N

dyne = 1.0e-5 * newton

# Pressure (pascal)
pascal = newton / meter2

Pa = pascal

bar = 1.0e5 * pascal

millibar = _pre.milli * bar

mbar = millibar

atm = 101325.0 * Pa

atmosphere = atm

# Mass [E][T^2][L^-2]
kilogram = joule * second * second / meter2
gram = _pre.milli * kilogram

quettagram = _pre.quetta * gram
ronnagram = _pre.ronna * gram
milligram = _pre.milli * gram
rontogram = _pre.ronto * gram

Qg = quettagram
Rg = ronnagram
kg = kilogram
g = gram
mg = milligram
rg = rontogram

# --------------------------------------------------------------------
# Derived units for electricity
# --------------------------------------------------------------------

# Electric charge (coulomb)
C = eplus / e_SI

coulomb = C

# Electric current (ampere)
A = C / s  # coulomb / second

ampere = A

milliampere = _pre.milli * ampere
microampere = _pre.micro * ampere
nanoampere = _pre.nano * ampere

mA = milliampere
uA = microampere
nA = nanoampere

# Electric potential
megavolt = megaelectronvolt / eplus
volt = _pre.micro * megavolt
kilovolt = _pre.kilo * volt

MV = megavolt
kV = kilovolt
V = volt

# Electric capacitance (farad)
F = C / V  # coulomb / volt

farad = F

millifarad = _pre.milli * farad
microfarad = _pre.micro * farad
nanofarad = _pre.nano * farad
picofarad = _pre.pico * farad

mF = millifarad
uF = microfarad
nF = nanofarad
pF = picofarad

# Electric resistance (ohm)
ohm = V / A  # volt / ampere

# Electric conductance (siemens)
S = 1.0 / ohm

siemens = S

# Magnetic Field (tesla)
T = volt * second / meter2

tesla = T

gauss = 1.0e-4 * tesla

kilogauss = _pre.kilo * gauss

G = gauss
Gs = gauss
kG = kilogauss
kGs = kilogauss

# Magnetic Flux (weber)
Wb = V * s  # volt * second

weber = Wb

milliweber = _pre.milli * weber
microweber = _pre.micro * weber
nanoweber = _pre.nano * weber

mWb = milliweber
uWb = microweber
nWb = nanoweber

Mx = 1.0e-8 * weber

maxwell = Mx

# Inductance (henry)
H = Wb / A  # weber / ampere

henry = H

# --------------------------------------------------------------------
# Units derived from luminous intensity (in candela)
# --------------------------------------------------------------------

# Luminous flux
lumen = candela * steradian

lm = lumen

# Illuminance, i.e. amount of luminous flux per unit area
lux = lumen / meter2

lx = lux

# --------------------------------------------------------------------
# Derived units for radiation
# --------------------------------------------------------------------

# Activity (becquerel)
Bq = 1.0 / second  # SI derived unit: s^-1

becquerel = Bq

kilobecquerel = _pre.kilo * becquerel
megabecquerel = _pre.mega * becquerel
gigabecquerel = _pre.giga * becquerel

kBq = kilobecquerel
MBq = megabecquerel
GBq = gigabecquerel

curie = 3.7e10 * becquerel

millicurie = _pre.milli * curie
microcurie = _pre.micro * curie
nanocurie = _pre.nano * curie

Ci = curie

mCi = millicurie
uCi = microcurie
nCi = nanocurie

# Absorbed dose (gray)
Gy = J / kg  # SI derived unit: joule / kilogram = m^2 / s^2

gray = Gy

megagray = _pre.mega * gray
kilogray = _pre.kilo * gray
milligray = _pre.milli * gray
microgray = _pre.micro * gray

MGy = megagray
kGy = kilogray
mGy = milligray
uGy = microgray

# Dose equivalent (sievert)
Sv = J / kg  # SI derived unit: joule / kilogram = m^2 / s^2

sievert = Sv

millisievert = _pre.milli * sievert
microsievert = _pre.micro * sievert

mSv = millisievert
uSv = microsievert

__all__ = (
    "GJ",
    "GW",
    "MJ",
    "MV",
    "MW",
    "A",
    "Bq",
    "C",
    "Ci",
    "EeV",
    "F",
    "G",
    "GBq",
    "GHz",
    "GeV",
    "Gs",
    "Gy",
    "H",
    "Hz",
    "J",
    "K",
    "MBq",
    "MGy",
    "MHz",
    "MeV",
    "Mx",
    "N",
    "Pa",
    "PeV",
    "Qg",
    "Rg",
    "S",
    "Sv",
    "T",
    "THz",
    "TeV",
    "V",
    "W",
    "Wb",
    "ZeV",
    "ab",
    "ampere",
    "angstrom",
    "atm",
    "atmosphere",
    "attobarn",
    "attosecond",
    "b",
    "bar",
    "barn",
    "becquerel",
    "candela",
    "cd",
    "centimeter",
    "centimeter2",
    "centimeter3",
    "cm",
    "cm2",
    "cm3",
    "coulomb",
    "curie",
    "d",
    "day",
    "deg",
    "degree",
    "dyne",
    "eV",
    "eV2",
    "e_SI",
    "electronvolt",
    "electronvolt2",
    "eplus",
    "erg",
    "exaelectronvolt",
    "farad",
    "fb",
    "femtobarn",
    "femtometer",
    "femtosecond",
    "fermi",
    "fm",
    "fm2",
    "fm3",
    "fs",
    "g",
    "gauss",
    "gigabecquerel",
    "gigaelectronvolt",
    "gigahertz",
    "gigajoule",
    "gigawatt",
    "gram",
    "gray",
    "h",
    "henry",
    "hertz",
    "hour",
    "invab",
    "invfb",
    "invmb",
    "invnb",
    "invpb",
    "invub",
    "joule",
    "kBq",
    "kG",
    "kGs",
    "kGy",
    "kHz",
    "kJ",
    "kV",
    "kW",
    "keV",
    "kelvin",
    "kg",
    "kilobecquerel",
    "kiloelectronvolt",
    "kilogauss",
    "kilogram",
    "kilogray",
    "kilohertz",
    "kilojoule",
    "kilometer",
    "kilometer2",
    "kilometer3",
    "kilovolt",
    "kilowatt",
    "km",
    "km2",
    "km3",
    "lm",
    "lumen",
    "lux",
    "lx",
    "m",
    "m2",
    "m3",
    "mA",
    "mCi",
    "mF",
    "mGy",
    "mSv",
    "mWb",
    "maxwell",
    "mb",
    "mbar",
    "megabecquerel",
    "megaelectronvolt",
    "megagray",
    "megahertz",
    "megajoule",
    "megavolt",
    "megawatt",
    "meter",
    "meter2",
    "meter3",
    "mg",
    "microampere",
    "microbarn",
    "microcurie",
    "microfarad",
    "microgray",
    "micrometer",
    "micron",
    "microsecond",
    "microsievert",
    "microweber",
    "milliampere",
    "millibar",
    "millibarn",
    "millicurie",
    "millifarad",
    "milligram",
    "milligray",
    "millimeter",
    "millimeter2",
    "millimeter3",
    "milliradian",
    "millisecond",
    "millisievert",
    "milliweber",
    "minute",
    "mm",
    "mm2",
    "mm3",
    "mol",
    "mole",
    "mrad",
    "ms",
    "nA",
    "nCi",
    "nF",
    "nWb",
    "nanoampere",
    "nanobarn",
    "nanocurie",
    "nanofarad",
    "nanometer",
    "nanosecond",
    "nanoweber",
    "nb",
    "newton",
    "ns",
    "ohm",
    "pF",
    "pascal",
    "pb",
    "petaelectronvolt",
    "picobarn",
    "picofarad",
    "picosecond",
    "ps",
    "quettagram",
    "rad",
    "radian",
    "rg",
    "ronnagram",
    "rontogram",
    "s",
    "second",
    "siemens",
    "sievert",
    "sr",
    "steradian",
    "teraelectronvolt",
    "terahertz",
    "tesla",
    "uA",
    "uCi",
    "uF",
    "uGy",
    "uSv",
    "uWb",
    "ub",
    "us",
    "volt",
    "watt",
    "weber",
    "y",
    "year",
    "yoctosecond",
    "ys",
    "zeptosecond",
    "zettaelectronvolt",
    "zs",
)


def __dir__() -> list[str]:
    return list(__all__)
