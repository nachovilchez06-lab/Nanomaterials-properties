import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
import matplotlib.pyplot as plt
from materials.data import GRAPHENE, CARBON_NANOTUBE, SILICON_NANOWIRE


def heat_evolution_at_center(N, dx, T_initial, T_boundary_left, T_boundary_right,
                                alpha, total_time, safety_factor=0.4, save_every=50):
    """
    Simula la difusión de calor y guarda la temperatura en el CENTRO
    de la barra en cada instante de tiempo.
    """
    dt = safety_factor * dx**2 / alpha
    r = alpha * dt / dx**2
    assert r <= 0.5, f"Inestable: r={r:.3f}"

    T = np.ones(N) * T_initial
    T[0] = T_boundary_left
    T[-1] = T_boundary_right

    timesteps = int(total_time / dt)
    center = N // 2

    times = []
    center_temps = []

    for n in range(timesteps):
        T_new = T.copy()
        T_new[1:-1] = T[1:-1] + r * (T[2:] - 2*T[1:-1] + T[:-2])
        T_new[0] = T_boundary_left
        T_new[-1] = T_boundary_right
        T = T_new

        if n % save_every == 0:
            times.append(n * dt)
            center_temps.append(T[center])

    return np.array(times), np.array(center_temps)


if __name__ == "__main__":
    materials = [GRAPHENE, CARBON_NANOTUBE, SILICON_NANOWIRE]
    colors = ["#00e5ff", "#ff6b6b", "#ffd93d"]

    fig, ax = plt.subplots(figsize=(9, 5))

    for material, color in zip(materials, colors):
        alpha = material["thermal_conductivity"] / (material["density"] * material["specific_heat"])
        times, temps = heat_evolution_at_center(
            N=100, dx=1e-8, T_initial=300,
            T_boundary_left=400, T_boundary_right=300,
            alpha=alpha, total_time=5e-9
        )
        ax.plot(times * 1e9, temps, label=material["name"], linewidth=2.5, color=color)

    ax.set_xlabel("Tiempo (ns)")
    ax.set_ylabel("Temperatura en el centro (K)")
    ax.set_title("Velocidad de calentamiento — comparación de materiales")
    ax.legend()
    plt.show()