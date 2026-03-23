#!/usr/bin/env python3
"""
Script de demostración automática del análisis de correlación.
Ejecuta un análisis completo sin requerir entrada del usuario.
"""

import sys
import os

# Agregar src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from src.modules import (
    CorrelationAnalyzer,
    generate_insights,
    get_insights_summary,
    DatabaseHandler,
    plot_correlation_heatmap,
    plot_pairplot,
    plot_correlation_bar,
    ResultsExporter,
)


def print_header(title: str) -> None:
    """Imprime un encabezado formateado."""
    print("\n" + "=" * 70)
    print(f" {title.center(68)} ")
    print("=" * 70 + "\n")


def main():
    """Ejecutar análisis automático completamente."""
    
    print_header("ANÁLISIS DE CORRELACIÓN - DEMOSTRACIÓN AUTOMÁTICA")
    print("Sistema profesional para análisis de correlaciones financieras")
    print("Versión 1.0.0")

    try:
        # 1. CARGAR DATOS
        print("\n► PASO 1: Carga de Datos")
        print("─" * 70)
        print("Cargando: data/financial_data.csv")
        
        analyzer = CorrelationAnalyzer()
        df = analyzer.load_data('data/financial_data.csv')
        print(f"✓ {df.shape[0]} filas y {df.shape[1]} columnas cargadas")

        # 2. INFORMACIÓN
        print("\n► PASO 2: Información del Dataset")
        print("─" * 70)
        
        info = analyzer.get_data_info()
        print(f"Dimensiones: {info['shape'][0]} filas × {info['shape'][1]} columnas")
        print(f"Columnas: {', '.join(info['columns'])}")
        print(f"Variables numéricas ({len(info['numeric_columns'])}): {', '.join(info['numeric_columns'])}")
        
        missing = info["missing_values"]
        missing_count = sum(missing.values())
        if missing_count > 0:
            print(f"\nValores nulos detectados: {missing_count}")
            for col, count in missing.items():
                if count > 0:
                    pct = info["missing_percentage"][col]
                    print(f"  • {col}: {count} ({pct}%)")

        # 3. LIMPIEZA
        print("\n► PASO 3: Limpieza de Datos (Estrategia: MEDIA)")
        print("─" * 70)
        
        before_shape = analyzer.df.shape[0]
        analyzer.clean_data(strategy='mean')
        after_shape = analyzer.df.shape[0]
        
        print(f"Datos limpios: {before_shape} → {after_shape} filas")
        print(f"✓ Valores nulos rellenados con la media de cada columna")

        # 4. ANÁLISIS DE CORRELACIÓN
        print("\n► PASO 4: Análisis de Correlación")
        print("─" * 70)
        print("Calculando matriz de correlación de Pearson...")
        
        corr_matrix = analyzer.calculate_correlation_matrix()
        print("✓ Matriz de correlación calculada")
        
        print("\n Matriz de Correlación:")
        print("─" * 70)
        print(corr_matrix.to_string())

        # 5. CORRELACIONES ALTAS
        print("\n\n► PASO 5: Identificación de Correlaciones Significativas")
        print("─" * 70)
        
        high_corr = analyzer.get_high_correlations(threshold=0.7)
        print(f"Encontradas {len(high_corr)} correlaciones significativas (|r| ≥ 0.7):\n")
        
        for i, (var1, var2, corr) in enumerate(high_corr, 1):
            direction = "↑↑" if corr > 0 else "↑↓"
            strength = "Muy Fuerte" if abs(corr) >= 0.9 else "Fuerte"
            print(f"  {i}. {var1:15} <--> {var2:15} {corr:7.3f}  ({strength}  {direction})")

        # 6. INSIGHTS AUTOMÁTICOS
        print("\n► PASO 6: Generación de Insights Automáticos")
        print("─" * 70)
        
        insights = generate_insights(corr_matrix, threshold=0.7, language='es')
        print(get_insights_summary(insights, top_n=5))

        # 7. VISUALIZACIONES
        print("► PASO 7: Creación de Visualizaciones")
        print("─" * 70)
        
        print("Generando heatmap...")
        plot_correlation_heatmap(corr_matrix, 'output/correlation_heatmap.png')
        
        if len(corr_matrix.columns) <= 6:
            print("Generando pairplot...")
            plot_pairplot(analyzer.df, columns=corr_matrix.columns.tolist(), 
                         output_path='output/pairplot.png')
        else:
            print("⚠ Pairplot omitido (demasiadas variables)")
        
        if high_corr:
            print("Generando gráfico de barras...")
            plot_correlation_bar(high_corr, output_path='output/correlation_bars.png', top_n=10)

        # 8. EXPORTACIÓN
        print("\n► PASO 8: Exportación de Resultados")
        print("─" * 70)
        
        exporter = ResultsExporter()
        
        print("Exportando a CSV...")
        exporter.export_to_csv(corr_matrix, insights)
        
        print("Exportando a Excel...")
        stats = {
            "Total de variables": len(corr_matrix.columns),
            "Correlaciones altas positivas": len([i for i in insights if i["direction"] == "positiva"]),
            "Correlaciones altas negativas": len([i for i in insights if i["direction"] == "negativa"]),
        }
        exporter.export_to_excel(corr_matrix, insights=insights, statistics=stats)
        
        print("Generando reporte de resumen...")
        exporter.export_summary_report(info, stats, insights)
        
        print("Exportando correlaciones altas...")
        exporter.export_high_correlations(high_corr)

        # 9. BASE DE DATOS
        print("\n► PASO 9: Almacenamiento en Base de Datos SQLite")
        print("─" * 70)
        
        with DatabaseHandler('data/analysis.db') as db:
            db.create_tables()
            print("✓ Tablas creadas")
            
            rows = db.insert_data(analyzer.df)
            print(f"✓ {rows} filas de datos insertadas")
            
            result_rows = db.insert_analysis_results(insights)
            print(f"✓ {result_rows} resultados de análisis insertados")

        # RESUMEN FINAL
        print_header("ANÁLISIS COMPLETADO EXITOSAMENTE ✓")
        print("Resultados generados:")
        print("  📊 output/correlation_heatmap.png        - Matriz visual de correlaciones")
        print("  📈 output/pairplot.png                   - Relaciones bivariadas")
        print("  📉 output/correlation_bars.png           - Ranking de correlaciones")
        print("  📄 output/correlation_results_*.csv      - Matriz en CSV")
        print("  📋 output/correlation_report_*.xlsx      - Reporte en Excel")
        print("  📝 output/summary_report_*.txt           - Resumen ejecutivo")
        print("  💾 data/analysis.db                      - Base de datos SQLite")
        print("\n✓ ¡Todos los análisis completados correctamente!")

    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
