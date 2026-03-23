#!/usr/bin/env python3
"""
Script principal de análisis de correlación.

Orquesta todo el flujo de análisis: carga de datos, limpieza,
cálculo de correlaciones, visualización y exportación de resultados.

Uso:
    python main.py --source csv --file data/financial_data.csv
    python main.py --source db --file data/analysis.db --columns Stock_A Stock_B
    python main.py --help
"""

import argparse
import sys
import os
from pathlib import Path

# Agregar src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from modules import (
    CorrelationAnalyzer,
    generate_insights,
    get_insights_summary,
    DatabaseHandler,
    plot_correlation_heatmap,
    plot_pairplot,
    plot_correlation_bar,
    plot_selected_correlations,
    ResultsExporter,
)


def print_header(title: str) -> None:
    """Imprime un encabezado formateado."""
    print("\n" + "=" * 70)
    print(f" {title.center(68)} ")
    print("=" * 70 + "\n")


def print_section(title: str) -> None:
    """Imprime el título de una sección."""
    print(f"\n► {title}")
    print("─" * 70)


def load_data_source(args) -> dict:
    """
    Carga datos desde la fuente especificada (CSV o BD).

    Returns:
        dict: Diccionario con DataFrame y metadata.
    """
    analyzer = CorrelationAnalyzer()

    if args.source == "csv":
        if not os.path.exists(args.file):
            print(f"✗ Error: Archivo {args.file} no encontrado")
            sys.exit(1)

        print(f"Cargando datos desde CSV: {args.file}")
        df = analyzer.load_data(args.file)
        print(f"✓ {df.shape[0]} filas y {df.shape[1]} columnas cargadas")

    elif args.source == "db":
        print(f"Cargando datos desde BD SQLite: {args.file}")
        db_handler = DatabaseHandler(args.file)
        db_handler.connect()

        if not db_handler.table_exists("financial_data"):
            print(
                "✗ Error: Tabla 'financial_data' no existe en la BD"
            )
            sys.exit(1)

        df = db_handler.load_from_db(table_name="financial_data")
        analyzer.df = df
        analyzer.original_df = df.copy()
        analyzer.numeric_columns = df.select_dtypes(
            include=["number"]
        ).columns.tolist()

        db_handler.disconnect()
        print(f"✓ {df.shape[0]} filas cargadas desde BD")

    return {
        "analyzer": analyzer,
        "df": df,
        "data_info": analyzer.get_data_info(),
    }


def show_data_info(data_info: dict) -> None:
    """Muestra información del dataset."""
    print_section("Información del Dataset")

    shape = data_info["shape"]
    print(f"Dimensiones: {shape[0]} filas × {shape[1]} columnas")

    print(f"Columnas: {', '.join(data_info['columns'])}")

    numeric = data_info["numeric_columns"]
    print(f"Variables numéricas ({len(numeric)}): {', '.join(numeric)}")

    missing = data_info["missing_values"]
    missing_count = sum(missing.values())
    if missing_count > 0:
        print(f"\nValores nulos por columna:")
        for col, count in missing.items():
            if count > 0:
                pct = data_info["missing_percentage"][col]
                print(f"  • {col}: {count} ({pct}%)")


def handle_missing_values(analyzer) -> None:
    """Solicita al usuario estrategia para manejar nulos."""
    print_section("Manejo de Valores Nulos")

    missing_count = analyzer.df.isnull().sum().sum()

    if missing_count == 0:
        print("✓ No hay valores nulos en los datos")
        return

    print(f"Total de valores nulos: {missing_count}")
    print("\nEstrategias disponibles:")
    print("  1. Media (recomendado)")
    print("  2. Mediana")
    print("  3. Eliminar filas")
    print("  4. Rellenar hacia adelante (series temporales)")

    choice = input("\nSelecciona estrategia (1-4) [1]: ").strip() or "1"

    strategy_map = {
        "1": "mean",
        "2": "median",
        "3": "drop",
        "4": "forward_fill",
    }

    if choice not in strategy_map:
        print("✗ Opción inválida, usando media")
        choice = "1"

    strategy = strategy_map[choice]
    before_shape = analyzer.df.shape[0]
    analyzer.clean_data(strategy=strategy)
    after_shape = analyzer.df.shape[0]

    if before_shape != after_shape:
        print(f"✓ Limpieza completada: {before_shape} → {after_shape} filas")
    else:
        print(f"✓ Valores nulos tratados con estrategia: {strategy}")

    missing_remaining = analyzer.df.isnull().sum().sum()
    if missing_remaining == 0:
        print("✓ Todos los valores nulos han sido tratados")


def calculate_and_analyze(analyzer, args) -> dict:
    """Calcula correlaciones y genera insights."""
    print_section("Análisis de Correlación")

    # Seleccionar columnas si es necesario
    if args.columns:
        columns_to_analyze = args.columns
        print(f"Analizando columnas: {', '.join(columns_to_analyze)}")
    else:
        columns_to_analyze = None
        print("Analizando todas las variables numéricas")

    # Calcular matriz
    print("Calculando matriz de correlación de Pearson...")
    corr_matrix = analyzer.calculate_correlation_matrix(
        columns=columns_to_analyze
    )
    print("✓ Matriz de correlación calculada")

    # Obtener correlaciones altas
    print("\nIdentificando correlaciones significativas (|r| ≥ 0.7)...")
    high_corr = analyzer.get_high_correlations(threshold=0.7)

    print(f"✓ Encontradas {len(high_corr)} correlaciones significativas")

    # Generar insights
    print("Generando insights automáticos...")
    insights = generate_insights(corr_matrix, threshold=0.7, language="es")
    print(f"✓ {len(insights)} insights generados")

    # Mostrar insights principales
    if insights:
        print("\n" + get_insights_summary(insights, top_n=5))

    return {
        "corr_matrix": corr_matrix,
        "high_correlations": high_corr,
        "insights": insights,
    }


def create_visualizations(
    df,
    corr_matrix,
    high_correlations,
    args
) -> None:
    """Crea visualizaciones del análisis."""
    print_section("Visualizaciones")

    # Heatmap
    print("Creando heatmap de correlación...")
    plot_correlation_heatmap(
        corr_matrix,
        output_path="output/correlation_heatmap.png"
    )

    # Pairplot
    if len(corr_matrix.columns) <= 6:
        print("Creando pairplot...")
        plot_pairplot(
            df,
            columns=corr_matrix.columns.tolist(),
            output_path="output/pairplot.png"
        )
    else:
        print("⚠ Pairplot omitido (demasiadas variables)")

    # Gráfico de barras de correlaciones altas
    if high_correlations:
        print("Creando gráfico de barras de correlaciones...")
        plot_correlation_bar(
            high_correlations,
            output_path="output/correlation_bars.png",
            top_n=10
        )

    # Gráfico of columnas seleccionadas
    if args.columns and len(args.columns) > 1:
        print("Creando gráfico de correlaciones seleccionadas...")
        try:
            plot_selected_correlations(
                df,
                columns=args.columns,
                output_path="output/selected_correlations.png"
            )
        except Exception as e:
            print(f"⚠ No se pudo crear gráfico: {str(e)}")


def export_results(analyzer, corr_matrix, insights) -> None:
    """Exporta los resultados a archivos."""
    print_section("Exportación de Resultados")

    exporter = ResultsExporter()

    # Obtener estadísticas
    stats = {
        "Total de variables": len(corr_matrix.columns),
        "Correlaciones altas positivas": len(
            [i for i in insights if i["direction"] == "positiva"]
        ),
        "Correlaciones altas negativas": len(
            [i for i in insights if i["direction"] == "negativa"]
        ),
    }

    # Exportar a CSV
    print("Exportando a CSV...")
    csv_path = exporter.export_to_csv(corr_matrix, insights)

    # Exportar a Excel
    print("Exportando a Excel...")
    excel_path = exporter.export_to_excel(
        corr_matrix,
        insights=insights,
        statistics=stats
    )

    # Reporte de resumen
    print("Generando reporte de resumen...")
    summary_path = exporter.export_summary_report(
        analyzer.get_data_info(),
        stats,
        insights
    )

    # Exportar correlaciones altas
    high_corr = analyzer.get_high_correlations(threshold=0.7)
    print("Exportando correlaciones altas...")
    high_corr_path = exporter.export_high_correlations(high_corr)

    print("\n✓ Todos los archivos han sido exportados exitosamente")


def save_to_database(analyzer, insights) -> None:
    """Guarda resultados en base de datos."""
    print_section("Almacenamiento en Base de Datos")

    db_path = "data/analysis.db"
    db_handler = DatabaseHandler(db_path)

    try:
        db_handler.connect()
        db_handler.create_tables()

        # Insertar datos financieros
        print("Guardando datos en BD...")
        rows = db_handler.insert_data(analyzer.df)
        print(f"✓ {rows} filas insertadas en tabla 'financial_data'")

        # Insertar resultados de análisis
        print("Guardando resultados de análisis...")
        insight_rows = db_handler.insert_analysis_results(insights)
        print(f"✓ {insight_rows} results insertados en tabla 'analysis_results'")

        print(f"✓ BD creada en: {db_path}")

    except Exception as e:
        print(f"✗ Error al guardar en BD: {str(e)}")

    finally:
        db_handler.disconnect()


def main():
    """Función principal."""
    parser = argparse.ArgumentParser(
        description=(
            "Análisis Profesional de Correlación de Datos Financieros"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python main.py --source csv --file data/financial_data.csv
  python main.py --source csv --columns Stock_A Stock_B Bond_Index
  python main.py --source db --file data/analysis.db
        """,
    )

    parser.add_argument(
        "--source",
        choices=["csv", "db"],
        default="csv",
        help="Fuente de datos: csv o db (default: csv)",
    )

    parser.add_argument(
        "--file",
        default="data/financial_data.csv",
        help="Ruta del archivo CSV o BD (default: data/financial_data.csv)",
    )

    parser.add_argument(
        "--columns",
        nargs="+",
        help="Columnas específicas a analizar (opcional)",
    )

    parser.add_argument(
        "--skip-db",
        action="store_true",
        help="Omitir guardado en base de datos",
    )

    parser.add_argument(
        "--skip-viz",
        action="store_true",
        help="Omitir generación de visualizaciones",
    )

    args = parser.parse_args()

    # Encabezado principal
    print_header("ANÁLISIS DE CORRELACIÓN DE DATOS")
    print("Sistema profesional para análisis de correlaciones financieras")
    print("Versión 1.0.0")

    try:
        # 1. Cargar datos
        print_section("Carga de Datos")
        data = load_data_source(args)
        analyzer = data["analyzer"]
        df = data["df"]

        # 2. Mostrar información
        show_data_info(data["data_info"])

        # 3. Manejar valores nulos
        handle_missing_values(analyzer)

        # 4. Análisis de correlación
        analysis = calculate_and_analyze(analyzer, args)

        # 5. Visualizaciones (opcional)
        if not args.skip_viz:
            create_visualizations(
                analyzer.df,
                analysis["corr_matrix"],
                analysis["high_correlations"],
                args,
            )

        # 6. Exportar resultados
        export_results(
            analyzer,
            analysis["corr_matrix"],
            analysis["insights"],
        )

        # 7. Guardar en BD (opcional)
        if not args.skip_db:
            save_to_database(analyzer, analysis["insights"])

        # Final summary
        print_header("ANÁLISIS COMPLETADO")
        print("✓ Todos los pasos se han ejecutado correctamente")
        print(f"✓ Resultados disponibles en: output/")
        print(f"✓ Base de datos: data/analysis.db")

    except Exception as e:
        print_header("ERROR")
        print(f"✗ {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
