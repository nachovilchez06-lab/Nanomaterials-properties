import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
from materials.data import GRAPHENE, CARBON_NANOTUBE, SILICON_NANOWIRE
from utils.plots import animate_material, animate_all_materials

# --- Parámetros comunes de la simulación ---
N = 100
dx = 1e-8
total_time = 5e-10
T_initial = 300
T_peak = 500


def heat_diffusion_1D(N, dx, dt, T_initial, T_peak, alpha, total_time, save_every=5):
    """Difusión de calor 1D con un pico de calor central, bordes libres."""
    T = np.ones(N) * T_initial
    T[N//2 - 2 : N//2 + 2] = T_peak

    r = alpha * dt / dx**2
    assert r <= 0.5, f"Inestable: r={r:.3f}"

    timesteps = int(total_time / dt)
    history = [T.copy()]

    for n in range(timesteps):
        T_new = T.copy()
        T_new[1:-1] = T[1:-1] + r * (T[2:] - 2*T[1:-1] + T[:-2])
        T = T_new

        if n % save_every == 0:
            history.append(T.copy())

    return T, history


if __name__ == "__main__":
    materials = [GRAPHENE, CARBON_NANOTUBE, SILICON_NANOWIRE]
    colors = ["#00e5ff", "#ff6b6b", "#ffd93d"]

    histories = []

    # --- Simular cada material y animarlo individualmente ---
    for material, color in zip(materials, colors):
        alpha = material["thermal_conductivity"] / (material["density"] * material["specific_heat"])
        dt = 0.4 * dx**2 / alpha

        print(f"\nSimulando {material['name']}...")
        result, history = heat_diffusion_1D(N, dx, dt, T_initial, T_peak, alpha, total_time)
        histories.append(history)

        animate_material(history, material_name=material["name"], dx=dx, color=color)

    # --- Igualar longitud de historiales (por si dt distinto da distinto nº de frames) ---
    min_frames = min(len(h) for h in histories)
    histories = [h[:min_frames] for h in histories]

    # --- Animación comparativa, todos juntos ---
    names = [m["name"] for m in materials]
    animate_all_materials(histories, names, colors, dx=dx)