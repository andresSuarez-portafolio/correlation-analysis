"""
Módulo de análisis de correlaciones.

Este módulo proporciona la funcionalidad principal para cargar datos,
limpiarlos y calcular matrices de correlación.

Clases:
    CorrelationAnalyzer: Clase principal para análisis de correlaciones.
"""

import pandas as pd
import numpy as np
from typing import Optional, List, Tuple
import warnings

warnings.filterwarnings("ignore")


class CorrelationAnalyzer:
    """
    Analizador de correlaciones para datos financieros y numéricos.

    Proporciona métodos para cargar datos, limpiarlos y calcular
    correlaciones de Pearson entre variables numéricas.

    Atributos:
        df (pd.DataFrame): DataFrame con los datos cargados.
        original_df (pd.DataFrame): Copia del DataFrame original.
        numeric_columns (List[str]): Lista de columnas numéricas.
        correlation_matrix (pd.DataFrame): Matriz de correlación calculada.
    """

    def __init__(self):
        """Inicializa el analizador de correlaciones."""
        self.df = None
        self.original_df = None
        self.numeric_columns = []
        self.correlation_matrix = None

    def load_data(self, filepath: str) -> pd.DataFrame:
        """
        Carga datos desde un archivo CSV.

        Args:
            filepath (str): Ruta del archivo CSV a cargar.

        Returns:
            pd.DataFrame: DataFrame con los datos cargados.

        Raises:
            FileNotFoundError: Si el archivo no existe.
            ValueError: Si el archivo está vacío o tiene formato inválido.

        Ejemplo:
            >>> analyzer = CorrelationAnalyzer()
            >>> df = analyzer.load_data('data/financial_data.csv')
            >>> print(df.shape)
            (100, 8)
        """
        try:
            self.df = pd.read_csv(filepath)
            self.original_df = self.df.copy()

            if self.df.empty:
                raise ValueError("El archivo CSV está vacío.")

            # Identificar columnas numéricas
            self.numeric_columns = self.df.select_dtypes(
                include=[np.number]
            ).columns.tolist()

            if not self.numeric_columns:
                raise ValueError(
                    "No hay columnas numéricas en el archivo CSV."
                )

            return self.df

        except FileNotFoundError:
            raise FileNotFoundError(
                f"El archivo {filepath} no existe."
            )
        except Exception as e:
            raise ValueError(f"Error al cargar el archivo: {str(e)}")

    def get_data_info(self) -> dict:
        """
        Obtiene información sobre los datos cargados.

        Returns:
            dict: Diccionario con información de los datos.

        Ejemplo:
            >>> info = analyzer.get_data_info()
            >>> print(info['shape'])
            (100, 8)
        """
        if self.df is None:
            raise ValueError("No hay datos cargados. Usa load_data() primero.")

        return {
            "shape": self.df.shape,
            "columns": self.df.columns.tolist(),
            "numeric_columns": self.numeric_columns,
            "dtypes": self.df.dtypes.to_dict(),
            "missing_values": self.df.isnull().sum().to_dict(),
            "missing_percentage": (
                (self.df.isnull().sum() / len(self.df) * 100)
                .round(2)
                .to_dict()
            ),
        }

    def clean_data(
        self, strategy: str = "mean", columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Limpia los datos manejo de valores nulos.

        Args:
            strategy (str): Estrategia de limpieza:
                - 'mean': Reemplaza con la media de la columna
                - 'median': Reemplaza con la mediana
                - 'drop': Elimina filas con valores nulos
                - 'forward_fill': Relleno hacia adelante (para series temporales)
            columns (Optional[List[str]]): Columnas específicas a limpiar.
                Si es None, limpia todas las columnas numéricas.

        Returns:
            pd.DataFrame: DataFrame limpio.

        Raises:
            ValueError: Si la estrategia no es válida.

        Ejemplo:
            >>> analyzer.clean_data(strategy='mean')
            >>> print(analyzer.df.isnull().sum())
        """
        if self.df is None:
            raise ValueError("No hay datos cargados. Usa load_data() primero.")

        valid_strategies = [
            "mean",
            "median",
            "drop",
            "forward_fill",
        ]
        if strategy not in valid_strategies:
            raise ValueError(
                f"Estrategia inválida. Usa una de: {valid_strategies}"
            )

        cols_to_clean = (
            columns if columns is not None else self.numeric_columns
        )

        if strategy == "mean":
            self.df[cols_to_clean] = self.df[cols_to_clean].fillna(
                self.df[cols_to_clean].mean()
            )
        elif strategy == "median":
            self.df[cols_to_clean] = self.df[cols_to_clean].fillna(
                self.df[cols_to_clean].median()
            )
        elif strategy == "drop":
            self.df = self.df.dropna(subset=cols_to_clean)
        elif strategy == "forward_fill":
            self.df[cols_to_clean] = self.df[cols_to_clean].fillna(
                method="ffill"
            ).fillna(method="bfill")

        return self.df

    def calculate_correlation_matrix(
        self, columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """
        Calcula la matriz de correlación de Pearson.

        Args:
            columns (Optional[List[str]]): Columnas específicas a correlacionar.
                Si es None, usa todas las columnas numéricas.

        Returns:
            pd.DataFrame: Matriz de correlacion de Pearson.

        Raises:
            ValueError: Si no hay suficientes datos para calcular correlación.

        Ejemplo:
            >>> corr_matrix = analyzer.calculate_correlation_matrix()
            >>> print(corr_matrix)
        """
        if self.df is None:
            raise ValueError("No hay datos cargados. Usa load_data() primero.")

        cols_to_use = (
            columns if columns is not None else self.numeric_columns
        )

        # Validar que las columnas existen
        missing_cols = [col for col in cols_to_use if col not in self.df.columns]
        if missing_cols:
            raise ValueError(
                f"Columnas no encontradas: {missing_cols}"
            )

        # Calcular matriz de correlación
        self.correlation_matrix = self.df[cols_to_use].corr(method="pearson")

        return self.correlation_matrix

    def get_correlation(self, var1: str, var2: str) -> float:
        """
        Obtiene la correlación entre dos variables específicas.

        Args:
            var1 (str): Primera variable.
            var2 (str): Segunda variable.

        Returns:
            float: Valor de correlación entre -1 y 1.

        Raises:
            ValueError: Si las variables no existen o no hay matriz calculada.

        Ejemplo:
            >>> corr = analyzer.get_correlation('Stock_A', 'Stock_B')
            >>> print(f"Correlación: {corr:.3f}")
        """
        if self.correlation_matrix is None:
            raise ValueError(
                "No hay matriz de correlación. Usa calculate_correlation_matrix() primero."
            )

        if var1 not in self.correlation_matrix.columns:
            raise ValueError(f"Variable '{var1}' no encontrada.")
        if var2 not in self.correlation_matrix.columns:
            raise ValueError(f"Variable '{var2}' no encontrada.")

        return self.correlation_matrix.loc[var1, var2]

    def get_high_correlations(
        self, threshold: float = 0.7, exclude_diagonal: bool = True
    ) -> List[Tuple[str, str, float]]:
        """
        Obtiene pares de variables con correlación alta.

        Args:
            threshold (float): Umbral de correlación mínima (0-1).
            exclude_diagonal (bool): Excluye correlaciones de variable consigo misma.

        Returns:
            List[Tuple[str, str, float]]: Lista de tuplas (var1, var2, correlación)
                ordenadas por correlación descendente.

        Ejemplo:
            >>> high_corr = analyzer.get_high_correlations(threshold=0.7)
            >>> for var1, var2, corr in high_corr:
            ...     print(f"{var1} - {var2}: {corr:.3f}")
        """
        if self.correlation_matrix is None:
            raise ValueError(
                "No hay matriz de correlación. Usa calculate_correlation_matrix() primero."
            )

        high_corr = []

        # Iterar sobre la matriz triangular superior
        for i in range(len(self.correlation_matrix.columns)):
            for j in range(i + 1, len(self.correlation_matrix.columns)):
                var1 = self.correlation_matrix.columns[i]
                var2 = self.correlation_matrix.columns[j]
                corr_value = self.correlation_matrix.iloc[i, j]

                # Considerar valor absoluto para detectar
                # correlaciones negativas altas
                if abs(corr_value) >= threshold:
                    high_corr.append((var1, var2, corr_value))

        # Ordenar por correlación absoluta descendente
        high_corr.sort(key=lambda x: abs(x[2]), reverse=True)

        return high_corr

    def reset_to_original(self) -> None:
        """
        Restaura los datos a su estado original.

        Útil si deseas deshacer cambios de limpieza o análisis.

        Ejemplo:
            >>> analyzer.reset_to_original()
            >>> print(analyzer.df.equals(analyzer.original_df))
            True
        """
        if self.original_df is None:
            raise ValueError("No hay datos originales para restaurar.")

        self.df = self.original_df.copy()
        self.correlation_matrix = None
