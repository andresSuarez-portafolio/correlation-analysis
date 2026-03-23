"""
Módulo de visualización de análisis de correlación.

Proporciona funciones para crear gráficos profesionales
de matrices de correlación y relaciones entre variables.

Funciones:
    plot_correlation_heatmap: Dibuja heatmap de correlaciones.
    plot_pairplot: Dibuja matriz de scatterplots.
    plot_selected_correlations: Visualiza variables seleccionadas.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, List
import os


def plot_correlation_heatmap(
    correlation_matrix: pd.DataFrame,
    output_path: str = "output/correlation_heatmap.png",
    figsize: tuple = (12, 10),
    cmap: str = "coolwarm"
) -> None:
    """
    Crea un heatmap profesional de la matriz de correlación.

    Args:
        correlation_matrix (pd.DataFrame): Matriz de correlación.
        output_path (str): Ruta donde guardar la imagen.
        figsize (tuple): Tamaño de la figura (ancho, alto).
        cmap (str): Mapa de colores de matplotlib.

    Ejemplo:
        >>> plot_correlation_heatmap(corr_matrix, 'output/heatmap.png')
    """
    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    plt.figure(figsize=figsize)

    # Crear heatmap con anotaciones
    sns.heatmap(
        correlation_matrix,
        annot=True,
        fmt=".2f",
        cmap=cmap,
        center=0,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
        vmin=-1,
        vmax=1,
    )

    plt.title(
        "Matriz de Correlación de Pearson",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    plt.xlabel("")
    plt.ylabel("")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    plt.tight_layout()

    # Guardar figura
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"✓ Heatmap guardado en: {output_path}")


def plot_pairplot(
    dataframe: pd.DataFrame,
    columns: Optional[List[str]] = None,
    output_path: str = "output/pairplot.png",
    figsize: Optional[tuple] = None,
) -> None:
    """
    Crea un pairplot (matriz de scatterplots) para múltiples variables.

    Útil para visualizar relaciones bivariadas y distribuciones.

    Args:
        dataframe (pd.DataFrame): DataFrame con los datos.
        columns (Optional[List[str]]): Columnas a incluir.
            Si es None, usa todas las numéricas.
        output_path (str): Ruta donde guardar la imagen.
        figsize (Optional[tuple]): Tamaño de la figura.
            Por defecto se calcula automáticamente.

    Ejemplo:
        >>> plot_pairplot(df, columns=['Stock_A', 'Stock_B', 'Bond_Index'])
    """
    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Seleccionar columnas
    if columns is None:
        df_plot = dataframe.select_dtypes(include=[np.number])
    else:
        df_plot = dataframe[columns].select_dtypes(include=[np.number])

    # Limpiar NaN para visualización
    df_plot = df_plot.dropna()

    # Calcular tamaño de figura si no se proporciona
    n_vars = len(df_plot.columns)
    if figsize is None:
        figsize = (4 * n_vars, 4 * n_vars)

    # Crear pairplot con seaborn
    pairplot = sns.pairplot(
        df_plot,
        diag_kind="hist",
        plot_kws={"alpha": 0.6, "edgecolor": "k"},
        diag_kws={"bins": 20, "edgecolor": "k"},
    )

    pairplot.fig.suptitle(
        "Matriz de Relaciones (PairPlot)",
        fontsize=14,
        fontweight="bold",
        y=1.00,
    )

    # Guardar figura
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"✓ Pairplot guardado en: {output_path}")


def plot_selected_correlations(
    dataframe: pd.DataFrame,
    columns: List[str],
    output_path: str = "output/selected_correlations.png",
    figsize: tuple = (14, 6)
) -> None:
    """
    Visualiza correlaciones de columnas seleccionadas.

    Crea scatterplots para pares específicos de variables.

    Args:
        dataframe (pd.DataFrame): DataFrame con los datos.
        columns (List[str]): Lista de columnas a correlacionar.
        output_path (str): Ruta donde guardar la imagen.
        figsize (tuple): Tamaño de la figura.

    Ejemplo:
        >>> plot_selected_correlations(
        ...     df,
        ...     columns=['Stock_A', 'Stock_B', 'Bond_Index']
        ... )
    """
    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Validar columnas
    available_cols = [col for col in columns if col in dataframe.columns]
    if not available_cols:
        raise ValueError("Ninguna de las columnas especificadas existe.")

    # Limpiar datos
    df_clean = dataframe[available_cols].dropna()

    n_cols = len(available_cols)
    n_plots = (n_cols * (n_cols - 1)) // 2

    if n_plots == 0:
        print("⚠ No hay suficientes variables para crear gráficos.")
        return

    # Crear subplots
    fig, axes = plt.subplots(
        (n_plots + 1) // 3,
        3 if n_plots >= 3 else n_plots,
        figsize=figsize,
    )

    # Aplanar array de axes si es multidimensional
    if n_plots == 1:
        axes = [axes]
    else:
        axes = axes.flatten()

    plot_idx = 0
    for i in range(len(available_cols)):
        for j in range(i + 1, len(available_cols)):
            var1 = available_cols[i]
            var2 = available_cols[j]

            # Crear scatter plot
            axes[plot_idx].scatter(
                df_clean[var1],
                df_clean[var2],
                alpha=0.6,
                edgecolors="k",
            )
            axes[plot_idx].set_xlabel(var1, fontsize=10)
            axes[plot_idx].set_ylabel(var2, fontsize=10)
            axes[plot_idx].grid(True, alpha=0.3)

            # Calcular y mostrar correlación
            corr = df_clean[var1].corr(df_clean[var2])
            axes[plot_idx].set_title(
                f"{var1} vs {var2}\n(r={corr:.3f})",
                fontsize=9,
            )

            plot_idx += 1

    # Ocultar subplots vacíos
    for idx in range(plot_idx, len(axes)):
        axes[idx].set_visible(False)

    plt.tight_layout()

    # Guardar figura
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"✓ Gráfico guardado en: {output_path}")


def plot_correlation_bar(
    high_correlations: List[tuple],
    output_path: str = "output/correlation_bars.png",
    figsize: tuple = (12, 6),
    top_n: int = 10
) -> None:
    """
    Crea un gráfico de barras con correlaciones ordenadas.

    Args:
        high_correlations (List[tuple]): Lista de (var1, var2, corr).
        output_path (str): Ruta donde guardar la imagen.
        figsize (tuple): Tamaño de la figura.
        top_n (int): Número de correlaciones a mostrar.

    Ejemplo:
        >>> high_corr = analyzer.get_high_correlations(threshold=0.5)
        >>> plot_correlation_bar(high_corr, top_n=10)
    """
    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    if not high_correlations:
        print("⚠ No hay correlaciones para visualizar.")
        return

    # Tomar top N
    top_corr = high_correlations[:top_n]

    # Preparar datos
    labels = [f"{var1} - {var2}" for var1, var2, _ in top_corr]
    values = [corr for _, _, corr in top_corr]
    colors = ["green" if v > 0 else "red" for v in values]

    # Crear gráfico
    fig, ax = plt.subplots(figsize=figsize)
    ax.barh(labels, values, color=colors, alpha=0.7, edgecolor="black")

    ax.set_xlabel("Coeficiente de Correlación", fontsize=12)
    ax.set_title(
        f"Top {len(top_corr)} Correlaciones (Pearson)",
        fontsize=14,
        fontweight="bold",
    )
    ax.axvline(x=0, color="black", linewidth=0.8)
    ax.set_xlim(-1, 1)
    ax.grid(True, alpha=0.3, axis="x")

    # Añadir valores en las barras
    for i, v in enumerate(values):
        ax.text(v + 0.02 if v > 0 else v - 0.02, i,
                f"{v:.3f}", va="center",
                ha="left" if v > 0 else "right", fontsize=9)

    plt.tight_layout()

    # Guardar figura
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"✓ Gráfico de barras guardado en: {output_path}")
