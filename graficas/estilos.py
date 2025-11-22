"""
Módulo de estilos para las gráficas del proyecto Migración Colombia 2020-2025.
Autor: Sneider
"""

import matplotlib.pyplot as plt
import seaborn as sns

# Paleta de colores del proyecto
COLORES = {
    "primario":   "#3498db",  # Azul
    "secundario": "#9b59b6",  # Morado
    "exito":      "#2ecc71",  # Verde
    "peligro":    "#e74c3c",  # Rojo
    "info":       "#1abc9c",  # Turquesa
}

def configurar_estilo_global():
    """
    Configura el estilo global para todas las gráficas del notebook.
    Llama a esta función una sola vez al inicio de tu análisis.
    """
    sns.set_style("whitegrid")

    # Configuración general de tamaños y fuentes
    plt.rcParams["figure.figsize"] = (10, 6)
    plt.rcParams["font.size"] = 10
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.labelsize"] = 12
    plt.rcParams["xtick.labelsize"] = 10
    plt.rcParams["ytick.labelsize"] = 10
    plt.rcParams["legend.fontsize"] = 10
    plt.rcParams["figure.titlesize"] = 16

    # Ciclo de colores
    plt.rcParams["axes.prop_cycle"] = plt.cycler(color=[
        COLORES["primario"],
        COLORES["secundario"],
        COLORES["exito"],
        COLORES["peligro"],
        COLORES["info"],
    ])
