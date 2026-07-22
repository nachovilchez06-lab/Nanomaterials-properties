GRAPHENE = {
    "name": "Graphene",
    "thermal_conductivity": 5000,   # W/(m·K)
    "density": 2267,                # kg/m3
    "specific_heat": 700,           # J/(kg·K)
    "electrical_conductivity": 1e6  # S/m
}

CARBON_NANOTUBE = {
    "name": "Carbon Nanotube",
    "thermal_conductivity": 3500,
    "density": 1350,
    "specific_heat": 600,
    "electrical_conductivity": 1e5
}

SILICON_NANOWIRE = {
    "name": "Silicon Nanowire",
    "thermal_conductivity": 150,
    "density": 2330,
    "specific_heat": 700,
    "electrical_conductivity": 1e-3
}

AVAILABLE_MATERIALS = {
    "graphene": GRAPHENE,
    "carbon_nanotube": CARBON_NANOTUBE,
    "silicon_nanowire": SILICON_NANOWIRE,
}