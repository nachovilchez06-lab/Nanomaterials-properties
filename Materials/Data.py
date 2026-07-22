import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

class Material:
    """
    Base class representing a nanomaterial and its physical properties.
    """
    def __init__(self, name, thermal_conductivity, density,
                 specific_heat, electrical_conductivity=None):
        self.name = name
        self.thermal_conductivity = thermal_conductivity      # W/(m·K)
        self.density = density                                # kg/m3
        self.specific_heat = specific_heat                    # J/(kg·K)
        self.electrical_conductivity = electrical_conductivity  # S/m

    @property
    def thermal_diffusivity(self):
        """alpha = k / (rho * cp)"""
        return self.thermal_conductivity / (self.density * self.specific_heat)

    def __repr__(self):
        return f"<Material: {self.name}>"


GRAPHENE = Material(
    name="Graphene",
    thermal_conductivity=5000,
    density=2267,
    specific_heat=700,
    electrical_conductivity=1e6
)

CARBON_NANOTUBE = Material(
    name="Carbon Nanotube",
    thermal_conductivity=3500,
    density=1350,
    specific_heat=600,
    electrical_conductivity=1e5
)

SILICON_NANOWIRE = Material(
    name="Silicon Nanowire",
    thermal_conductivity=150,
    density=2330,
    specific_heat=700,
    electrical_conductivity=1e-3
)

AVAILABLE_MATERIALS = {
    "graphene": GRAPHENE,
    "carbon_nanotube": CARBON_NANOTUBE,
    "silicon_nanowire": SILICON_NANOWIRE,
}