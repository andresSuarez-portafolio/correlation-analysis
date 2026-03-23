"""
EJEMPLOS DE USO DEL PROYECTO
============================

Este archivo contiene ejemplos prácticos de cómo usar cada módulo
del proyecto de análisis de correlación.

Todos los ejemplos asumen que has instalado las dependencias:
    pip install -r requirements.txt
"""

# ============================================================================
# EJEMPLO 1: USO BÁSICO - ANÁLISIS SIMPLE CON CSV
# ============================================================================

def ejemplo_1_basico():
    """Análisis básico cargando datos desde CSV."""
    from src.modules import CorrelationAnalyzer
    
    # Crear analizador
    analyzer = CorrelationAnalyzer()
    
    # Cargar datos
    df = analyzer.load_data('data/financial_data.csv')
    print(f"Datos cargados: {df.shape}")
    
    # Limpiar valores nulos con la media
    analyzer.clean_data(strategy='mean')
    print("Datos limpiados")
    
    # Calcular correlaciones
    corr_matrix = analyzer.calculate_correlation_matrix()
    print("\nMatriz de correlación:")
    print(corr_matrix)
    
    # Obtener correlaciones altas
    high_corr = analyzer.get_high_correlations(threshold=0.7)
    print(f"\nEncontradas {len(high_corr)} correlaciones altas:")
    for var1, var2, corr in high_corr:
        print(f"  {var1} <-> {var2}: {corr:.3f}")


# ============================================================================
# EJEMPLO 2: SELECCIONAR COLUMNAS ESPECÍFICAS
# ============================================================================

def ejemplo_2_columnas_selectivas():
    """Analizar solo algunas variables específicas."""
    from src.modules import CorrelationAnalyzer
    
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    analyzer.clean_data(strategy='median')
    
    # Analizar solo estas columnas
    columnas = ['Stock_A', 'Stock_B', 'Bond_Index']
    corr_matrix = analyzer.calculate_correlation_matrix(columns=columnas)
    
    print("Matriz de correlación (columnas selectivas):")
    print(corr_matrix)
    
    # Correlación entre dos variables específicas
    corr_ab = analyzer.get_correlation('Stock_A', 'Stock_B')
    print(f"\nCorrelación entre Stock_A y Stock_B: {corr_ab:.4f}")


# ============================================================================
# EJEMPLO 3: GENERAR INSIGHTS AUTOMÁTICOS
# ============================================================================

def ejemplo_3_insights():
    """Generar conclusiones automáticas en lenguaje natural."""
    from src.modules import CorrelationAnalyzer, generate_insights, get_insights_summary
    
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    analyzer.clean_data(strategy='mean')
    corr_matrix = analyzer.calculate_correlation_matrix()
    
    # Generar insights
    insights = generate_insights(corr_matrix, threshold=0.7, language='es')
    
    print("INSIGHTS AUTOMÁTICOS:")
    print("=" * 70)
    print(get_insights_summary(insights, top_n=5))
    
    print("\nDETALLE DE CADA INSIGHT:")
    print("=" * 70)
    for insight in insights[:3]:
        print(f"\n{insight['insight']}")
        print(f"  Força: {insight['strength']}")
        print(f"  Dirección: {insight['direction']}")


# ============================================================================
# EJEMPLO 4: VISUALIZACIONES
# ============================================================================

def ejemplo_4_visualizaciones():
    """Crear gráficos profesionales."""
    from src.modules import (
        CorrelationAnalyzer,
        plot_correlation_heatmap,
        plot_pairplot,
        plot_correlation_bar
    )
    
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    analyzer.clean_data(strategy='mean')
    corr_matrix = analyzer.calculate_correlation_matrix()
    
    # Heatmap
    print("Generando heatmap...")
    plot_correlation_heatmap(corr_matrix, 'output/heatmap_ejemplo.png')
    
    # Pairplot
    print("Generando pairplot...")
    plot_pairplot(analyzer.df, 'output/pairplot_ejemplo.png')
    
    # Gráfico de barras
    print("Generando gráfico de barras...")
    high_corr = analyzer.get_high_correlations(threshold=0.7)
    plot_correlation_bar(high_corr, 'output/bars_ejemplo.png', top_n=8)
    
    print("✓ Gráficos guardados en output/")


# ============================================================================
# EJEMPLO 5: EXPORTAR RESULTADOS
# ============================================================================

def ejemplo_5_exportar():
    """Guardar resultados en CSV y Excel."""
    from src.modules import CorrelationAnalyzer, generate_insights, ResultsExporter
    
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    analyzer.clean_data(strategy='mean')
    corr_matrix = analyzer.calculate_correlation_matrix()
    
    insights = generate_insights(corr_matrix, threshold=0.7)
    
    # Exportar
    exporter = ResultsExporter()
    
    # A CSV
    csv_path = exporter.export_to_csv(corr_matrix, insights)
    print(f"CSV guardado en: {csv_path}")
    
    # A Excel
    excel_path = exporter.export_to_excel(corr_matrix, insights)
    print(f"Excel guardado en: {excel_path}")
    
    # Reporte de texto
    summary_path = exporter.export_summary_report(
        analyzer.get_data_info(),
        {'Total correlaciones': len(insights)},
        insights
    )
    print(f"Reporte guardado en: {summary_path}")


# ============================================================================
# EJEMPLO 6: BASE DE DATOS SQLITE
# ============================================================================

def ejemplo_6_base_de_datos():
    """Guardar datos y resultados en SQLite."""
    from src.modules import CorrelationAnalyzer, DatabaseHandler, generate_insights
    
    # Análisis
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    analyzer.clean_data(strategy='mean')
    corr_matrix = analyzer.calculate_correlation_matrix()
    insights = generate_insights(corr_matrix, threshold=0.7)
    
    # Base de datos con context manager (seguro)
    with DatabaseHandler('data/ejemplo.db') as db:
        # Crear tablas
        db.create_tables()
        print("✓ Tablas creadas")
        
        # Insertar datos financieros
        rows = db.insert_data(analyzer.df)
        print(f"✓ {rows} filas insertadas")
        
        # Insertar resultados de análisis
        result_rows = db.insert_analysis_results(insights)
        print(f"✓ {result_rows} resultados insertados")
    
    # Consultar después (nueva conexión)
    db2 = DatabaseHandler('data/ejemplo.db')
    db2.connect()
    
    df_recuperado = db2.load_from_db()
    print(f"\n✓ Datos recuperados de BD: {df_recuperado.shape}")
    
    # Consulta personalizada
    results_df = db2.load_from_db(
        query="SELECT * FROM analysis_results WHERE correlation_value > 0.8"
    )
    print(f"✓ Correlaciones > 0.8: {len(results_df)} resultados")
    
    db2.disconnect()


# ============================================================================
# EJEMPLO 7: ANÁLISIS AVANZADO CON MÚLTIPLES ESTRATEGIAS
# ============================================================================

def ejemplo_7_avanzado():
    """Comparar diferentes estrategias de limpieza."""
    from src.modules import CorrelationAnalyzer
    
    # Estrategia 1: Media
    analyzer1 = CorrelationAnalyzer()
    analyzer1.load_data('data/financial_data.csv')
    analyzer1.clean_data(strategy='mean')
    corr1 = analyzer1.calculate_correlation_matrix()
    
    # Estrategia 2: Mediana
    analyzer2 = CorrelationAnalyzer()
    analyzer2.load_data('data/financial_data.csv')
    analyzer2.clean_data(strategy='median')
    corr2 = analyzer2.calculate_correlation_matrix()
    
    # Estrategia 3: Eliminar filas
    analyzer3 = CorrelationAnalyzer()
    analyzer3.load_data('data/financial_data.csv')
    analyzer3.clean_data(strategy='drop')
    corr3 = analyzer3.calculate_correlation_matrix()
    
    # Comparar resultados
    print("Diferencias en correlación Stock_A vs Stock_B:")
    print(f"  Con media:    {corr1.loc['Stock_A', 'Stock_B']:.4f}")
    print(f"  Con mediana:  {corr2.loc['Stock_A', 'Stock_B']:.4f}")
    print(f"  Sin nulos:    {corr3.loc['Stock_A', 'Stock_B']:.4f}")


# ============================================================================
# EJEMPLO 8: PIPELINE COMPLETO
# ============================================================================

def ejemplo_8_pipeline_completo():
    """Pipeline de análisis end-to-end."""
    from src.modules import (
        CorrelationAnalyzer,
        generate_insights,
        ResultsExporter,
        DatabaseHandler,
        plot_correlation_heatmap,
    )
    
    print("1. Cargando datos...")
    analyzer = CorrelationAnalyzer()
    analyzer.load_data('data/financial_data.csv')
    
    print("2. Limpiando datos...")
    info = analyzer.get_data_info()
    print(f"   Filas: {info['shape'][0]}, Columnas: {info['shape'][1]}")
    analyzer.clean_data(strategy='mean')
    
    print("3. Calculando correlaciones...")
    corr_matrix = analyzer.calculate_correlation_matrix()
    
    print("4. Generando insights...")
    insights = generate_insights(corr_matrix, threshold=0.7)
    print(f"   Encontrados {len(insights)} insights")
    
    print("5. Creando visualizaciones...")
    plot_correlation_heatmap(corr_matrix, 'output/heatmap_pipeline.png')
    
    print("6. Exportando resultados...")
    exporter = ResultsExporter()
    exporter.export_to_excel(corr_matrix, insights)
    exporter.export_summary_report(info, {}, insights)
    
    print("7. Guardando en BD...")
    with DatabaseHandler('data/pipeline.db') as db:
        db.create_tables()
        db.insert_data(analyzer.df)
        db.insert_analysis_results(insights)
    
    print("\n✓ PIPELINE COMPLETADO EXITOSAMENTE")


# ============================================================================
# EJECUTAR EJEMPLOS
# ============================================================================

if __name__ == "__main__":
    import sys
    
    ejemplos = {
        '1': ('Básico', ejemplo_1_basico),
        '2': ('Columnas selectivas', ejemplo_2_columnas_selectivas),
        '3': ('Insights automáticos', ejemplo_3_insights),
        '4': ('Visualizaciones', ejemplo_4_visualizaciones),
        '5': ('Exportar resultados', ejemplo_5_exportar),
        '6': ('Base de datos', ejemplo_6_base_de_datos),
        '7': ('Análisis avanzado', ejemplo_7_avanzado),
        '8': ('Pipeline completo', ejemplo_8_pipeline_completo),
    }
    
    if len(sys.argv) > 1:
        num = sys.argv[1]
        if num in ejemplos:
            nombre, func = ejemplos[num]
            print(f"\n{'='*70}")
            print(f"EJECUTANDO EJEMPLO {num}: {nombre.upper()}")
            print(f"{'='*70}\n")
            try:
                func()
                print(f"\n{'='*70}")
                print("✓ EJEMPLO COMPLETADO EXITOSAMENTE")
                print(f"{'='*70}\n")
            except Exception as e:
                print(f"\n✗ Error: {str(e)}")
                sys.exit(1)
        else:
            print(f"Ejemplo {num} no encontrado")
    else:
        print("\n╔" + "="*68 + "╗")
        print("║" + " EJEMPLOS DE USO DEL PROYECTO DE ANÁLISIS DE CORRELACIÓN ".center(68) + "║")
        print("╚" + "="*68 + "╝\n")
        
        for num, (nombre, _) in ejemplos.items():
            print(f"  {num}. {nombre}")
        
        print("\nUso:")
        print(f"  python examples.py <número>\n")
        print("Ejemplo:")
        print(f"  python examples.py 1  # Ejecuta el ejemplo básico\n")
