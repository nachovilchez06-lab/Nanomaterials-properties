import matplotlib.pyplot as plt
import numpy as np
import os

# Estilo oscuro general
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


def graficar_resultado(datos, nombre_material="Material", titulo=None, guardar=False):
    """
    Grafica el resultado final de UN material.
    Si guardar=True, guarda la imagen en results/graficas/
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.arange(len(datos))

    for lw, alpha in zip([8, 5, 2], [0.08, 0.15, 1]):
        ax.plot(x, datos, color="#00e5ff", linewidth=lw, alpha=alpha)
    ax.fill_between(x, datos, min(datos), color="#00e5ff", alpha=0.08)

    ax.set_xlabel("Posición (nm)")
    ax.set_ylabel("Valor simulado")
    ax.set_title(titulo or f"Resultado — {nombre_material}",
                 fontsize=14, fontweight="bold", color="#f0f6fc")
    ax.grid(True, linewidth=0.5)
    for spine in ax.spines.values():
        spine.set_visible(False)
    plt.tight_layout()

    if guardar:
        os.makedirs("results/graficas", exist_ok=True)
        ruta = f"results/graficas/{nombre_material.lower().replace(' ', '_')}.png"
        plt.savefig(ruta, dpi=150)
        print(f"Gráfica guardada en: {ruta}")

    plt.show()


def guardar_datos(datos, nombre_archivo):
    """
    Guarda un array de resultados numéricos en results/datos/ como CSV.
    """
    os.makedirs("results/datos", exist_ok=True)
    ruta = f"results/datos/{nombre_archivo}.csv"
    np.savetxt(ruta, datos, delimiter=",")
    print(f"Datos guardados en: {ruta}")