"""
Módulo de exportación de resultados de análisis.

Proporciona funcionalidad para exportar resultados de correlación
en formatos CSV y Excel con formato profesional.

Clases:
    ResultsExporter: Gestor de exportación de resultados.
"""

import pandas as pd
from typing import List, Dict, Optional
import os
from datetime import datetime


class ResultsExporter:
    """
    Exporta resultados de análisis de correlación en múltiples formatos.

    Proporciona métodos para guardar matrices de correlación, insights
    y estadísticas en CSV y Excel con formato profesional.

    Atributos:
        output_dir (str): Directorio de salida para archivos exportados.
    """

    def __init__(self, output_dir: str = "output"):
        """
        Inicializa el exportador.

        Args:
            output_dir (str): Directorio donde se guardarán los archivos.
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def _get_filename(
        self,
        prefix: str = "results",
        extension: str = "csv"
    ) -> str:
        """
        Genera nombre de archivo con timestamp.

        Args:
            prefix (str): Prefijo del archivo.
            extension (str): Extensión del archivo.

        Returns:
            str: Nombre del archivo con timestamp.
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{prefix}_{timestamp}.{extension}"
        return filename

    def export_to_csv(
        self,
        correlation_matrix: pd.DataFrame,
        insights: Optional[List[Dict]] = None,
        filename: Optional[str] = None
    ) -> str:
        """
        Exporta resultados a archivo CSV.

        Crea un archivo con la matriz de correlación y opcionalmente
        una sección con los insights generados.

        Args:
            correlation_matrix (pd.DataFrame): Matriz de correlación.
            insights (Optional[List[Dict]]): Lista de insights.
            filename (Optional[str]): Nombre del archivo.
                Si es None, se genera automáticamente.

        Returns:
            str: Ruta del archivo exportado.

        Ejemplo:
            >>> exporter = ResultsExporter()
            >>> path = exporter.export_to_csv(corr_matrix, insights)
            >>> print(f"Archivo guardado en: {path}")
        """
        if filename is None:
            filename = self._get_filename("correlation_results")

        filepath = os.path.join(self.output_dir, filename)

        # Exportar matriz de correlación
        correlation_matrix.to_csv(filepath)

        # Añadir insights al final del archivo si existen
        if insights:
            with open(filepath, "a") as f:
                f.write("\n\n=== INSIGHTS ADICIONALES ===\n\n")
                for insight in insights:
                    f.write(f"{insight['insight']}\n")

        print(f"✓ Matriz de correlación exportada a: {filepath}")
        return filepath

    def export_to_excel(
        self,
        correlation_matrix: pd.DataFrame,
        insights: Optional[List[Dict]] = None,
        statistics: Optional[Dict] = None,
        filename: Optional[str] = None
    ) -> str:
        """
        Exporta resultados a archivo Excel con formato profesional.

        Crea múltiples hojas: una para la matriz de correlación,
        otra para insights y otra para estadísticas.

        Args:
            correlation_matrix (pd.DataFrame): Matriz de correlación.
            insights (Optional[List[Dict]]): Lista de insights.
            statistics (Optional[Dict]): Estadísticas adicionales.
            filename (Optional[str]): Nombre del archivo.

        Returns:
            str: Ruta del archivo exportado.

        Ejemplo:
            >>> path = exporter.export_to_excel(
            ...     corr_matrix,
            ...     insights=insights,
            ...     statistics=stats_dict
            ... )
        """
        if filename is None:
            filename = self._get_filename("correlation_report", "xlsx")

        filepath = os.path.join(self.output_dir, filename)

        # Crear escritor de Excel
        with pd.ExcelWriter(filepath, engine="openpyxl") as writer:
            # Hoja 1: Matriz de correlación
            correlation_matrix.to_excel(
                writer,
                sheet_name="Correlación"
            )

            # Hoja 2: Insights
            if insights:
                insights_df = pd.DataFrame(insights)
                insights_df.to_excel(
                    writer,
                    sheet_name="Insights",
                    index=False
                )

            # Hoja 3: Estadísticas
            if statistics:
                stats_df = pd.DataFrame(
                    list(statistics.items()),
                    columns=["Métrica", "Valor"]
                )
                stats_df.to_excel(
                    writer,
                    sheet_name="Estadísticas",
                    index=False
                )

        # Aplicar formato básico (requiere openpyxl)
        self._format_excel_file(filepath)

        print(f"✓ Reporte Excel guardado en: {filepath}")
        return filepath

    def _format_excel_file(self, filepath: str) -> None:
        """
        Aplica formatos profesionales al archivo Excel.

        Args:
            filepath (str): Ruta del archivo Excel.
        """
        try:
            from openpyxl import load_workbook
            from openpyxl.styles import PatternFill, Font, Alignment

            wb = load_workbook(filepath)

            # Formato para la hoja de correlación
            if "Correlación" in wb.sheetnames:
                ws = wb["Correlación"]

                # Color de encabezados
                header_fill = PatternFill(
                    start_color="366092",
                    end_color="366092",
                    fill_type="solid"
                )
                header_font = Font(color="FFFFFF", bold=True)

                # Aplicar a la primera fila
                for cell in ws[1]:
                    cell.fill = header_fill
                    cell.font = header_font
                    cell.alignment = Alignment(
                        horizontal="center",
                        vertical="center"
                    )

                # Ajustar ancho de columnas
                for column in ws.columns:
                    max_length = 15
                    column_letter = column[0].column_letter
                    ws.column_dimensions[column_letter].width = max_length

            wb.save(filepath)

        except ImportError:
            print("⚠ openpyxl no disponible. Saltando formato.")

    def export_summary_report(
        self,
        dataframe_info: Dict,
        correlation_stats: Dict,
        insights: List[Dict],
        output_prefix: str = "summary_report"
    ) -> str:
        """
        Exporta un reporte resumido del análisis completo.

        Args:
            dataframe_info (Dict): Información del dataset.
            correlation_stats (Dict): Estadísticas de correlación.
            insights (List[Dict]): Lista de insights principales.
            output_prefix (str): Prefijo del archivo de salida.

        Returns:
            str: Ruta del archivo exportado.

        Ejemplo:
            >>> path = exporter.export_summary_report(
            ...     info, stats, insights
            ... )
        """
        filename = self._get_filename(output_prefix, "txt")
        filepath = os.path.join(self.output_dir, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            # Encabezado
            f.write("=" * 70 + "\n")
            f.write("REPORTE DE ANÁLISIS DE CORRELACIÓN\n")
            f.write("=" * 70 + "\n\n")

            # Información del dataset
            f.write("INFORMACIÓN DEL DATASET\n")
            f.write("-" * 70 + "\n")
            if isinstance(dataframe_info, dict):
                f.write(f"Filas: {dataframe_info.get('shape', (0, 0))[0]}\n")
                f.write(f"Columnas: {dataframe_info.get('shape', (0, 0))[1]}\n")
                f.write(
                    f"Variables numéricas: "
                    f"{len(dataframe_info.get('numeric_columns', []))}\n"
                )
            f.write("\n")

            # Estadísticas de correlación
            f.write("ESTADÍSTICAS DE CORRELACIÓN\n")
            f.write("-" * 70 + "\n")
            if isinstance(correlation_stats, dict):
                for key, value in correlation_stats.items():
                    f.write(f"{key}: {value}\n")
            f.write("\n")

            # Insights principales
            f.write("INSIGHTS PRINCIPALES\n")
            f.write("-" * 70 + "\n")
            for i, insight in enumerate(insights[:10], 1):
                f.write(f"{i}. {insight.get('insight', 'N/A')}\n")
            f.write("\n")

            # Pie
            f.write("=" * 70 + "\n")
            f.write(f"Generado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

        print(f"✓ Reporte de resumen guardado en: {filepath}")
        return filepath

    def export_high_correlations(
        self,
        high_correlations: List[tuple],
        filename: Optional[str] = None,
        threshold: float = 0.7
    ) -> str:
        """
        Exporta solo las correlaciones altas a CSV.

        Args:
            high_correlations (List[tuple]): Lista de (var1, var2, corr).
            filename (Optional[str]): Nombre del archivo.
            threshold (float): Umbral usado para filtrar.

        Returns:
            str: Ruta del archivo exportado.

        Ejemplo:
            >>> high_corr = analyzer.get_high_correlations(threshold=0.7)
            >>> path = exporter.export_high_correlations(high_corr)
        """
        if filename is None:
            filename = self._get_filename("high_correlations")

        filepath = os.path.join(self.output_dir, filename)

        # Crear DataFrame
        df_export = pd.DataFrame(
            high_correlations,
            columns=["Variable_1", "Variable_2", "Correlación"]
        )

        # Añadir interpretación
        df_export["Dirección"] = df_export["Correlación"].apply(
            lambda x: "Positiva" if x > 0 else "Negativa"
        )
        df_export["Fuerza"] = df_export["Correlación"].abs().apply(
            lambda x: (
                "Muy Fuerte" if x >= 0.9 else
                "Fuerte" if x >= 0.7 else
                "Moderada" if x >= 0.5 else "Débil"
            )
        )

        df_export.to_csv(filepath, index=False)

        print(f"✓ Correlaciones altas exportadas a: {filepath}")
        return filepath
