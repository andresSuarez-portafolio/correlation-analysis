"""
Módulo de generación de insights automáticos.

Analiza matrices de correlación para generar conclusiones
automáticas en lenguaje natural sobre relaciones entre variables.

Funciones:
    generate_insights: Extrae insights de correlaciones.
"""

import pandas as pd
from typing import List, Dict, Tuple


def generate_insights(
    correlation_matrix: pd.DataFrame,
    threshold: float = 0.7,
    language: str = "es"
) -> List[Dict[str, str]]:
    """
    Genera insights automáticos a partir de una matriz de correlación.

    Analiza pares de variables con alta correlación positiva o negativa
    y genera descripciones en lenguaje natural.

    Args:
        correlation_matrix (pd.DataFrame): Matriz de correlación de Pearson.
        threshold (float): Umbral mínimo de correlación absoluta (0-1).
            Por defecto 0.7 para detectar correlaciones significativas.
        language (str): Idioma para los insights ('es' o 'en').

    Returns:
        List[Dict[str, str]]: Lista de diccionarios con estructura:
            {
                'var1': str,
                'var2': str,
                'correlation': float,
                'strength': str,  # 'muy fuerte', 'fuerte', 'moderada'
                'direction': str,  # 'positiva', 'negativa'
                'insight': str,    # Descripción textual del insight
            }

    Ejemplo:
        >>> corr_matrix = pd.DataFrame(
        ...     {'A': [1.0, 0.85], 'B': [0.85, 1.0]},
        ...     index=['A', 'B']
        ... )
        >>> insights = generate_insights(corr_matrix, threshold=0.7)
        >>> print(insights[0]['insight'])
        'A y B tienen una correlación positiva muy fuerte (0.850)'
    """
    if correlation_matrix is None or correlation_matrix.empty:
        raise ValueError(
            "La matriz de correlación está vacía o es None."
        )

    if not (0 <= threshold <= 1):
        raise ValueError("El threshold debe estar entre 0 y 1.")

    insights = []

    # Iterar sobre la matriz triangular superior
    # para evitar duplicados
    cols = correlation_matrix.columns
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            var1 = cols[i]
            var2 = cols[j]
            corr_value = correlation_matrix.iloc[i, j]

            # Filtrar por threshold
            if abs(corr_value) < threshold:
                continue

            # Determinar fuerza de la correlación
            abs_corr = abs(corr_value)
            if abs_corr >= 0.9:
                strength = "muy fuerte"
            elif abs_corr >= 0.7:
                strength = "fuerte"
            elif abs_corr >= 0.5:
                strength = "moderada"
            else:
                strength = "débil"

            # Determinar dirección
            if corr_value > 0:
                direction = "positiva"
                if language == "es":
                    relation_text = "tienden a moverse en la misma dirección"
                else:
                    relation_text = "tend to move in the same direction"
            else:
                direction = "negativa"
                if language == "es":
                    relation_text = "tienden a moverse en direcciones opuestas"
                else:
                    relation_text = "tend to move in opposite directions"

            # Generar descripción en lenguaje natural
            if language == "es":
                insight_text = (
                    f"'{var1}' y '{var2}' tienen una correlación "
                    f"{direction} {strength} ({corr_value:.3f}). "
                    f"Esto significa que {relation_text}."
                )
            else:
                insight_text = (
                    f"'{var1}' and '{var2}' have a {strength} {direction} "
                    f"correlation ({corr_value:.3f}). "
                    f"This means that {relation_text}."
                )

            insight_dict = {
                "var1": var1,
                "var2": var2,
                "correlation": round(corr_value, 3),
                "strength": strength,
                "direction": direction,
                "insight": insight_text,
            }

            insights.append(insight_dict)

    # Ordenar por correlación absoluta descendente
    insights.sort(key=lambda x: abs(x["correlation"]), reverse=True)

    return insights


def get_insights_summary(
    insights: List[Dict[str, str]], top_n: int = 5
) -> str:
    """
    Genera un resumen textual de los insights principales.

    Args:
        insights (List[Dict[str, str]]): Lista de insights generados.
        top_n (int): Número de insights principales a incluir.

    Returns:
        str: Resumen textual formateado.

    Ejemplo:
        >>> summary = get_insights_summary(insights, top_n=3)
        >>> print(summary)
    """
    if not insights:
        return "No se encontraron correlaciones significativas."

    summary = "=== RESUMEN DE INSIGHTS ===\n\n"
    summary += f"Se encontraron {len(insights)} correlaciones significativas. "
    summary += f"Las {min(top_n, len(insights))} principales son:\n\n"

    for i, insight in enumerate(insights[:top_n], 1):
        summary += f"{i}. {insight['insight']}\n"

    return summary
