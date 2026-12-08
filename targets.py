#This file is used to set the targets for the turbine performance calculations
from constants import derived_values, given_variables

targets = {
    "psi": 2*derived_values["ws"]/(given_variables["u"]**2),  # Stage loading coefficient
    "phi": 0.9,  # Flow coefficient
    "R": .47,  # Degree of Reaction
}

Ca = given_variables["u"]*targets["phi"]

print(targets["psi"])
