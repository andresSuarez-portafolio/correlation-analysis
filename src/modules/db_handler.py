"""
Módulo de gestión de base de datos SQLite.

Proporciona funcionalidad para crear, leer y escribir datos en SQLite,
facilitando el almacenamiento persistente de análisis de correlación.

Clases:
    DatabaseHandler: Gestor de operaciones en base de datos SQLite.
"""

import sqlite3
import pandas as pd
from typing import Optional, List
from pathlib import Path


class DatabaseHandler:
    """
    Gestor de base de datos SQLite para análisis de correlación.

    Proporciona métodos para crear tablas, insertar datos, consultar
    y exportar resultados de análisis de correlación.

    Atributos:
        db_path (str): Ruta del archivo de base de datos SQLite.
        connection (sqlite3.Connection): Conexión activa a la BD.
    """

    def __init__(self, db_path: str = "data/analysis.db"):
        """
        Inicializa el gestor de base de datos.

        Args:
            db_path (str): Ruta del archivo SQLite.
                Por defecto: 'data/analysis.db'
        """
        self.db_path = db_path
        self.connection = None
        self._ensure_db_exists()

    def _ensure_db_exists(self) -> None:
        """Crea el directorio si no existe."""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> None:
        """
        Establece conexión con la base de datos.

        Raises:
            sqlite3.DatabaseError: Si hay error al conectar.
        """
        try:
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row
        except sqlite3.DatabaseError as e:
            raise sqlite3.DatabaseError(
                f"Error al conectar a la BD: {str(e)}"
            )

    def disconnect(self) -> None:
        """Cierra la conexión con la base de datos."""
        if self.connection:
            self.connection.close()
            self.connection = None

    def create_tables(self) -> None:
        """
        Crea las tablas necesarias para almacenar datos financieros
        y resultados de análisis.

        Tablas creadas:
            - financial_data: Datos financieros originales
            - analysis_results: Resultados de análisis de correlación
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor()

        # Tabla de datos financieros
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS financial_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                stock_a REAL,
                stock_b REAL,
                stock_c REAL,
                bond_index REAL,
                volatility REAL,
                market_cap REAL,
                interest_rate REAL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Tabla de resultados de análisis
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analysis_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                variable_1 TEXT NOT NULL,
                variable_2 TEXT NOT NULL,
                correlation_value REAL NOT NULL,
                correlation_strength TEXT,
                correlation_direction TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        self.connection.commit()

    def insert_data(
        self,
        dataframe: pd.DataFrame,
        table_name: str = "financial_data"
    ) -> int:
        """
        Inserta datos desde un DataFrame a la base de datos.

        Args:
            dataframe (pd.DataFrame): DataFrame con datos a insertar.
            table_name (str): Nombre de la tabla destino.

        Returns:
            int: Número de filas insertadas.

        Raises:
            sqlite3.DatabaseError: Si hay error en la inserción.

        Ejemplo:
            >>> handler = DatabaseHandler()
            >>> handler.connect()
            >>> handler.create_tables()
            >>> rows_inserted = handler.insert_data(df)
            >>> print(f"Insertadas: {rows_inserted} filas")
        """
        if not self.connection:
            self.connect()

        try:
            # Limpiar valores NaN para inserción
            df_clean = dataframe.where(pd.notna(dataframe), None)

            # Insertarcolumnas coincidir con la tabla
            if table_name == "financial_data":
                # Asegurarse de que columnas existan
                required_cols = [
                    "date", "stock_a", "stock_b", "stock_c",
                    "bond_index", "volatility", "market_cap", "interest_rate"
                ]
                # Normalizar nombres de columnas
                df_normalized = df_clean.copy()
                df_normalized.columns = df_normalized.columns.str.lower()

                # Mapear columnas con guiones bajos
                column_mapping = {
                    "stock_a": "stock_a",
                    "stock_b": "stock_b",
                    "stock_c": "stock_c",
                    "bond_index": "bond_index",
                    "volatility": "volatility",
                    "market_cap": "market_cap",
                    "interest_rate": "interest_rate",
                    "date": "date",
                }

                for old_col, new_col in column_mapping.items():
                    if old_col in df_normalized.columns:
                        df_normalized[new_col] = df_normalized[old_col]

                cols_to_insert = [col for col in required_cols
                                  if col in df_normalized.columns]
                df_insert = df_normalized[cols_to_insert]
            else:
                df_insert = df_clean

            # Insertar en la BD
            df_insert.to_sql(
                table_name,
                self.connection,
                if_exists="append",
                index=False
            )

            self.connection.commit()
            return len(df_insert)

        except Exception as e:
            raise sqlite3.DatabaseError(
                f"Error al insertar datos: {str(e)}"
            )

    def load_from_db(
        self,
        query: Optional[str] = None,
        table_name: str = "financial_data"
    ) -> pd.DataFrame:
        """
        Carga datos desde la base de datos a un DataFrame.

        Args:
            query (Optional[str]): Consulta SQL personalizada.
                Si es None, lee toda la tabla.
            table_name (str): Nombre de la tabla a leer
                (usado si query es None).

        Returns:
            pd.DataFrame: DataFrame con los datos consultados.

        Raises:
            sqlite3.DatabaseError: Si hay error en la consulta.

        Ejemplo:
            >>> df = handler.load_from_db(table_name='financial_data')
            >>> print(df.head())
        """
        if not self.connection:
            self.connect()

        try:
            if query is None:
                query = f"SELECT * FROM {table_name}"

            return pd.read_sql_query(query, self.connection)

        except Exception as e:
            raise sqlite3.DatabaseError(
                f"Error al consultar BD: {str(e)}"
            )

    def insert_analysis_results(
        self,
        insights: List[dict]
    ) -> int:
        """
        Inserta resultados de análisis de correlación.

        Args:
            insights (List[dict]): Lista de insights con estructura:
                {
                    'var1': str,
                    'var2': str,
                    'correlation': float,
                    'strength': str,
                    'direction': str,
                }

        Returns:
            int: Número de resultados insertados.

        Ejemplo:
            >>> handler.insert_analysis_results(insights)
            >>> print("Resultados guardados")
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor()

        for insight in insights:
            cursor.execute("""
                INSERT INTO analysis_results
                (variable_1, variable_2, correlation_value,
                 correlation_strength, correlation_direction)
                VALUES (?, ?, ?, ?, ?)
            """, (
                insight['var1'],
                insight['var2'],
                insight['correlation'],
                insight['strength'],
                insight['direction'],
            ))

        self.connection.commit()
        return len(insights)

    def get_all_tables(self) -> List[str]:
        """
        Obtiene lista de todas las tablas en la BD.

        Returns:
            List[str]: Nombres de las tablas.
        """
        if not self.connection:
            self.connect()

        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table';"
        )
        tables = [row[0] for row in cursor.fetchall()]
        return tables

    def table_exists(self, table_name: str) -> bool:
        """
        Verifica si una tabla existe en la BD.

        Args:
            table_name (str): Nombre de la tabla.

        Returns:
            bool: True si la tabla existe.
        """
        return table_name in self.get_all_tables()

    def clear_table(self, table_name: str) -> None:
        """
        Vacía todos los datos de una tabla.

        Args:
            table_name (str): Nombre de la tabla a limpiar.

        Raises:
            sqlite3.DatabaseError: Si la tabla no existe.
        """
        if not self.connection:
            self.connect()

        if not self.table_exists(table_name):
            raise sqlite3.DatabaseError(f"Tabla '{table_name}' no existe.")

        cursor = self.connection.cursor()
        cursor.execute(f"DELETE FROM {table_name}")
        self.connection.commit()

    def close(self) -> None:
        """Cierra la conexión con seguridad."""
        self.disconnect()

    def __enter__(self):
        """Context manager: entrada."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager: salida."""
        self.disconnect()
