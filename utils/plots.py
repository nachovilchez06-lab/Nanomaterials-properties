import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.cm as cm
import numpy as np
import os

# --- Estilo oscuro general para todas las gráficas ---
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor": "#0d1117",
    "axes.edgecolor": "#30363d",
    "axes.labelcolor": "#c9d1d9",
    "xtick.color": "#8b949e",
    "ytick.color": "#8b949e",
    "text.color": "#c9d1d9",
    "grid.color": "#21262d",
    "font.size": 11,
})


def plot_results(data, material_name="Material", title=None, save=False, dx=1e-8):
    """
    Grafica el resultado final (estático) de UN material.
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(data)) * dx * 1e9

    for lw, alpha in zip([8, 5, 2], [0.08, 0.15, 1]):
        ax.plot(x, data, color="#00e5ff", linewidth=lw, alpha=alpha)
    ax.fill_between(x, data, min(data), color="#00e5ff", alpha=0.08)

    ax.set_xlabel("Position (nm)")
    ax.set_ylabel("Temperature (K)")
    ax.set_title(title or f"Result — {material_name}",
                 fontsize=14, fontweight="bold", color="#f0f6fc")
    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)
    plt.tight_layout()

    if save:
        os.makedirs("results/plots", exist_ok=True)
        path = f"results/plots/{material_name.lower().replace(' ', '_')}.png"
        plt.savefig(path, dpi=150)
        print(f"Plot saved to: {path}")

    plt.show()


def save_data(data, filename):
    """
    Guarda un array de resultados numéricos en results/data/ como CSV.
    """
    os.makedirs("results/data", exist_ok=True)
    path = f"results/data/{filename}.csv"
    np.savetxt(path, data, delimiter=",")
    print(f"Data saved to: {path}")


def animate_simulation(history, material_name="Material", interval_ms=30):
    """
    Anima la evolución del perfil de temperatura a lo largo del tiempo
    (versión simple, sin efecto glow).
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(history[0]))

    line, = ax.plot(x, history[0], color="#00e5ff", linewidth=2.5)

    ax.set_xlabel("Position (nm)")
    ax.set_ylabel("Temperature (K)")
    ax.set_title(f"Simulación — {material_name}",
                 fontsize=14, fontweight="bold", color="#f0f6fc")
    ax.set_ylim(np.min(history) - 5, np.max(history) + 5)
    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)

    def update(frame):
        line.set_ydata(history[frame])
        return line,

    anim = FuncAnimation(fig, update, frames=len(history),
                           interval=interval_ms, blit=False, repeat=False)
    plt.tight_layout()
    plt.show()
    return anim


def animate_material(history, material_name="Material", dx=1e-8,
                       color="#00e5ff", interval_ms=40):
    """
    Anima la evolución de la difusión de calor de UN material,
    con estilo oscuro y efecto de brillo (glow).
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(history[0])) * dx * 1e9

    lines = []
    for lw, a in zip([8, 5, 2], [0.08, 0.15, 1]):
        line, = ax.plot(x, history[0], color=color, linewidth=lw, alpha=a)
        lines.append(line)

    ax.set_xlabel("Position (nm)")
    ax.set_ylabel("Temperature (K)")
    title = ax.set_title(f"{material_name} — t = 0", fontsize=14,
                          fontweight="bold", color="#f0f6fc")
    ax.set_ylim(np.min(history) - 5, np.max(history) + 5)
    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)

    def update(frame):
        for line in lines:
            line.set_ydata(history[frame])
        title.set_text(f"{material_name} — frame {frame}/{len(history)-1}")
        return lines + [title]

    anim = FuncAnimation(fig, update, frames=len(history),
                           interval=interval_ms, blit=False, repeat=False)
    plt.tight_layout()
    plt.show()
    return anim


def animate_all_materials(histories, material_names, colors, dx=1e-8, interval_ms=40):
    """
    Anima la evolución de la difusión de calor de VARIOS materiales
    a la vez, superpuestos, con leyenda (estilo comparativo).
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    x = np.arange(len(histories[0][0])) * dx * 1e9

    lines = []
    for history, name, color in zip(histories, material_names, colors):
        line, = ax.plot(x, history[0], color=color, linewidth=2.5, label=name)
        lines.append(line)

    ax.set_xlabel("Position (nm)")
    ax.set_ylabel("Temperature (K)")
    title = ax.set_title("Comparación de materiales — t = 0",
                          fontsize=14, fontweight="bold", color="#f0f6fc")

    all_max = max(np.max(h) for h in histories)
    all_min = min(np.min(h) for h in histories)
    ax.set_ylim(all_min - 5, all_max + 5)

    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.legend(frameon=True, facecolor="#161b22", edgecolor="#30363d",
              labelcolor="#c9d1d9", loc="upper right")

    n_frames = min(len(h) for h in histories)

    def update(frame):
        for line, history in zip(lines, histories):
            line.set_ydata(history[frame])
        title.set_text(f"Comparación de materiales — frame {frame}/{n_frames-1}")
        return lines + [title]

    anim = FuncAnimation(fig, update, frames=n_frames,
                           interval=interval_ms, blit=False, repeat=False)
    plt.tight_layout()
    plt.show()
    return anim


def plot_evolution_trail(history, material_name="Material", dx=1e-8, cmap_name="plasma"):
    """
    Muestra la evolución completa como curvas superpuestas con degradado
    de color (vista estática tipo "rastro"), sin animación.
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    n_frames = len(history)
    x = np.arange(len(history[0])) * dx * 1e9

    colors = cm.get_cmap(cmap_name)(np.linspace(0.15, 0.95, n_frames))

    for i, (T_frame, color) in enumerate(zip(history, colors)):
        alpha_line = 0.25 if i < n_frames - 1 else 1.0
        lw = 1.2 if i < n_frames - 1 else 3
        ax.plot(x, T_frame, color=color, alpha=alpha_line, linewidth=lw)

    ax.set_xlabel("Position (nm)")
    ax.set_ylabel("Temperature (K)")
    ax.set_title(f"Evolución térmica — {material_name}",
                 fontsize=14, fontweight="bold", color="#f0f6fc")
    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)

    sm = plt.cm.ScalarMappable(cmap=cmap_name, norm=plt.Normalize(0, n_frames))
    sm.set_array([])
    cbar = fig.colorbar(sm, ax=ax)
    cbar.set_label("Paso de tiempo")
    cbar.ax.yaxis.set_tick_params(color="#8b949e")
    cbar.outline.set_visible(False)

    plt.tight_layout()
    plt.show()