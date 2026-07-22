import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Materials.Data import GRAPHENE
from utils.plots import plot_results, save_data

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#Parameters of graphene
L = 1e-6  # Length of the graphene sheet (1 micrometer)
N=100  # Number of spatial points
dx = 1e-9  # Spatial step size (1 nanometer)
dt = 1e-12  # Time step size (1 picosecond)
total_time = 10e-9  # Total simulation time (10 nanoseconds)
T_initial = 300  # Initial temperature (300 K)
T_boundary = 400  # Boundary temperature (400 K)
kappa = GRAPHENE['thermal_conductivity']  # Thermal conductivity of graphene
rho = GRAPHENE['density']  # Density of graphene
Cp = GRAPHENE['specific_heat']  # Specific heat capacity of graphene
alpha = kappa / (rho * Cp)  # Thermal diffusivity

def heat_graphene_1D(N, dx, dt, T_initial, T_boundary, alpha, total_time):
    """
    Resuelve la ecuación de difusión de calor 1D con diferencias finitas,
    con condiciones de frontera fijas (Dirichlet) en ambos extremos.
    """
    # Initialize temperature array
    T = np.ones(N) * T_initial
    T[0]=T[-1]=T_boundary  # Set boundary conditions
    r = alpha * dt / dx**2   # número de Courant — debe ser <= 0.5 para estabilidad
    assert r <= 0.5, f"Inestable: r={r:.3f}, reduce dt o aumenta dx"

    timesteps = int(total_time / dt)
    

 
