import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Materials.Properties import GRAPHENE
from thermal_conduction.equations import heat_diffusion_1D_fourier
from utils.plots import plot_result, save_data

if __name__ == "__main__":
    result = heat_diffusion_1D_fourier(GRAPHENE)

    plot_result(result, material_name=GRAPHENE.name, save=True)
    save_data(result, filename="graphene_1D_thermal_conduction")