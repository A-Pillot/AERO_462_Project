import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import scipy as sp
from constants import given_variables, universal_constants, derived_values
from targets import targets


  # --- Thermo Calculations ---

def T(TiT, Ca, Cp) :
    """
    This function calculates the static temperature at any given point in the turbine.
    """
    return TiT - (Ca**2)/(2*Cp)

def rho(T, TiT, rho0, gamma):
    """
    This function calculates the density at any given point in the turbine.
    """
    return rho0 * (T/TiT)**(1/(gamma-1))

def A(m, rho, Ca):
    """
    This function calculates the area at any given point in the turbine.
    """
    return m/(rho*Ca)   