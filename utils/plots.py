import matplotlib.pyplot as plt
import numpy as np
import os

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


def plot_results(data, material_name="Material", title=None, save=False):
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(data))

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
    os.makedirs("results/data", exist_ok=True)
    path = f"results/data/{filename}.csv"
    np.savetxt(path, data, delimiter=",")
    print(f"Data saved to: {path}")