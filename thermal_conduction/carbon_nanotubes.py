import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from materials.data import CARBON_NANOTUBE
from utils.plots import animate_simulation, plot_results, save_data

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#Parameters of carbon nanotube
L = 1e-6  # Length of the carbon nanotube sheet (1 micrometer)
N=100  # Number of spatial points
dx = 1e-8  # Spatial step size (1 nanometer)
total_time = 10e-9  # Total simulation time (10 nanoseconds)
T_initial = 300  # Initial temperature (300 K)
T_boundary_left = 400  # Boundary temperature (400 K)
T_boundary_right = 300  # Boundary temperature (300 K)
kappa = CARBON_NANOTUBE['thermal_conductivity']  # Thermal conductivity of carbon nanotube
rho = CARBON_NANOTUBE['density']  # Density of carbon nanotube
Cp = CARBON_NANOTUBE['specific_heat']  # Specific heat capacity of carbon nanotube
alpha = kappa / (rho * Cp)  # Thermal diffusivity
dt = 0.5 * dx**2 / alpha  # Adjust dt for stability
def heat_nanotube_1D(N, dx, dt, T_initial, T_boundary_left, T_boundary_right, alpha, total_time=total_time):
    """
    Resuelve la ecuación de difusión de calor 1D con diferencias finitas,
    con condiciones de frontera fijas (Dirichlet) en ambos extremos.
    """
    # Initialize temperature array
    T = np.ones(N) * T_initial
    T[0]=T_boundary_left  # Set boundary conditions
    T[-1]=T_boundary_right # Set boundary conditions
    r = alpha * dt / dx**2   # número de Courant — debe ser <= 0.5 para estabilidad
    assert r <= 0.5, f"Inestable: r={r:.3f}, reduce dt o aumenta dx"

    timesteps = int(total_time / dt)
    print(f"dt = {dt:.3e} s | timesteps = {timesteps}")   # añade esto para ver el número
    history = [T.copy()]  # Store the initial state
    for n in range(timesteps):
        T_new = T.copy()  # Create a copy to hold the new temperatures
            
        T_new[1:-1] = T[1:-1] + r * (T[2:] - 2*T[1:-1] + T[:-2])
        T_new[0] = T_boundary_left  # Reapply boundary conditions
        T_new[-1] = T_boundary_right  # Reapply boundary conditions
        T = T_new  # Update the temperature array for the next iteration
        history.append(T.copy())  # Store the current state
    return T,history
 

if __name__ == "__main__":
    result, history = heat_nanotube_1D(N, dx, dt, T_initial, T_boundary_left,
                                T_boundary_right, alpha, total_time)
    #plot_results(result, material_name=CARBON_NANOTUBE["name"], save=True, dx=dx)

    save_data(result, filename="carbon_nanotube_thermal_conduction")
    animate_simulation(history, material_name=CARBON_NANOTUBE["name"], interval_ms=100)