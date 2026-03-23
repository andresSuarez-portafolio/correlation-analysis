# Análisis Profesional de Correlación de Datos Financieros

![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue)
![License MIT](https://img.shields.io/badge/License-MIT-green)
![Status Active](https://img.shields.io/badge/Status-Active-brightgreen)

## 📋 Descripción del Proyecto

Sistema empresarial profesional para análisis y visualización de correlaciones de datos financieros. Diseñado para identificar automáticamente relaciones entre variables, generar insights actionables y exportar resultados en múltiples formatos.

Ideal para analistas financieros, científicos de datos y desarrolladores junior/intermedio que deseen demostrar competencias en:
- Análisis exploratorio de datos (EDA)
- Visualización profesional
- Arquitectura modular
- Buenas prácticas de código Python

## ✨ Características Principales

### 📊 Análisis de Correlación
- ✅ Cálculo de matriz de correlación de Pearson
- ✅ Identificación automática de correlaciones altas/bajas
- ✅ Soporte para cualquier número de variables numéricas
- ✅ Correlaciones específicas entre pares de variables

### 🧹 Limpieza de Datos
- ✅ Manejo automático de valores nulos
- ✅ 4 estrategias: media, mediana, eliminación, relleño progresivo
- ✅ Información detallada de valores faltantes
- ✅ Validación de datos antes del análisis

### 🎨 Visualizaciones
- ✅ Heatmap profesional de matriz de correlación
- ✅ PairPlot con distribuciones y scatter plots
- ✅ Gráfico de barras de correlaciones principales
- ✅ Gráficos de correlaciones seleccionadas
- ✅ Formato publication-ready (300 DPI)

### 🎯 Insights Automáticos
- ✅ Generación automática de conclusiones en lenguaje natural
- ✅ Clasificación de fuerza: muy fuerte, fuerte, moderada, débil
- ✅ Detección de direcciones: positiva/negativa
- ✅ Soporte multiidioma (español, inglés)

### 💾 Exportación
- ✅ CSV con matriz y insights
- ✅ Excel con formato profesional (multisheet)
- ✅ Reporte de texto con resumen ejecutivo
- ✅ BD SQLite para análisis históricos

### 🗄️ Base de Datos
- ✅ Almacenamiento en SQLite (sin configuración)
- ✅ Tablas: datos financieros + resultados análisis
- ✅ CRUD operations para gestión de datos
- ✅ Context manager para manejo automático

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|-----------|---------|----------|
| **Python** | 3.8+ | Lenguaje principal |
| **pandas** | 2.1.4 | Manipulación de datos |
| **numpy** | 1.24.3 | Cálculos numéricos |
| **seaborn** | 0.13.0 | Visualizaciones estadísticas |
| **matplotlib** | 3.8.2 | Gráficos base |
| **scipy** | 1.11.4 | Funciones estadísticas |
| **openpyxl** | 3.1.1 | Exportación a Excel |
| **sqlite3** | stdlib | Base de datos |

## 📁 Estructura del Proyecto

```
correlation-analysis/
├── data/                          # Datos y configuración
│   └── financial_data.csv         # Dataset de ejemplo (100 registros)
│
├── src/                           # Código fuente
│   ├── __init__.py
│   ├── modules/                   # Módulos principales
│   │   ├── __init__.py
│   │   ├── correlation_analyzer.py    # Core: análisis de correlación
│   │   ├── insights_generator.py      # Generación automática de insights
│   │   ├── db_handler.py             # Gestión de SQLite
│   │   ├── visualizer.py             # Visualizaciones
│   │   └── exporter.py               # Exportación a CSV/Excel
│   │
│   └── utils/                     # Funciones auxiliares
│       └── __init__.py
│
├── output/                        # Resultados (generado)
│   ├── correlation_heatmap.png
│   ├── pairplot.png
│   ├── correlation_bars.png
│   ├── correlation_results_*.csv
│   ├── correlation_report_*.xlsx
│   └── summary_report_*.txt
│
├── main.py                        # Script principal (CLI)
├── requirements.txt               # Dependencias Python
├── README.md                      # Este archivo
├── .gitignore                     # Archivos a ignorar
└── LICENSE                        # Licencia MIT
```

## 🚀 Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes)
- Git (opcional, para control de versiones)

### Paso 1: Clonar o descargar el repositorio

```bash
# Con Git
git clone https://github.com/tu-usuario/correlation-analysis.git
cd correlation-analysis

# O descargar ZIP y extraer
unzip correlation-analysis.zip
cd correlation-analysis
```

### Paso 2: Crear entorno virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### Paso 3: Instalar dependencias

```bash
pip install -r requirements.txt
```

**Verificar instalación:**
```bash
python -c "import pandas, seaborn, matplotlib; print('✓ Todas las dependencias instaladas')"
```

## 📖 Guía de Uso

### Opción 1: Uso Básico (Recomendado para principiantes)

```bash
# Ejecutar con datos de ejemplo incluidos
python main.py
```

**Salida esperada:**
```
======================================================================
           ANÁLISIS DE CORRELACIÓN DE DATOS
======================================================================

Sistema profesional para análisis de correlaciones financieras
Versión 1.0.0

► Carga de Datos
──────────────────────────────────────────────────────────────────────
Cargando datos desde CSV: data/financial_data.csv
✓ 91 filas y 8 columnas cargadas

► Información del Dataset
──────────────────────────────────────────────────────────────────────
Dimensiones: 91 filas × 8 columnas
Columnas: Date, Stock_A, Stock_B, Stock_C, Bond_Index, Volatility, Market_Cap, Interest_Rate
Variables numéricas (7): Stock_A, Stock_B, Stock_C, Bond_Index, Volatility, Market_Cap, Interest_Rate

Valores nulos por columna:
  • Stock_A: 3 (3.30%)
  • Stock_B: 1 (1.10%)

► Manejo de Valores Nulos
──────────────────────────────────────────────────────────────────────
Total de valores nulos: 4
...
✓ Análisis completado
✓ Resultados disponibles en: output/
```

### Opción 2: Especificar fuente de datos

```bash
# Desde CSV
python main.py --source csv --file data/financial_data.csv

# Desde base de datos SQLite
python main.py --source db --file data/analysis.db
```

### Opción 3: Analizar columnas específicas

```bash
# Analizar solo Stock_A, Stock_B y Bond_Index
python main.py --columns Stock_A Stock_B Bond_Index

# Generar gráfico adicional solo para estas variables
```

### Opción 4: Opciones avanzadas

```bash
# Omitir visualizaciones (más rápido)
python main.py --skip-viz

# Omitir guardado en base de datos
python main.py --skip-db

# Combinar opciones
python main.py --columns Stock_A Stock_B --skip-viz
```

### Opción 5: Mostrar ayuda

```bash
python main.py --help
```

## 📊 Ejemplo de Salida

Después de ejecutar el análisis, se generan automáticamente:

### 1. **Heatmap de Correlación** (`correlation_heatmap.png`)
Matriz visual con código de colores:
- 🔴 Rojo intenso: correlación negativa fuerte (-1)
- ⚪ Blanco: sin correlación (0)
- 🔵 Azul intenso: correlación positiva fuerte (+1)

### 2. **Insights Automáticos**
```
=== RESUMEN DE INSIGHTS ===

Se encontraron 8 correlaciones significativas. Las 5 principales son:

1. 'Bond_Index' y 'Interest_Rate' tienen una correlación positiva muy fuerte (0.921). 
   Esto significa que tienden a moverse en la misma dirección.

2. 'Stock_A' y 'Stock_C' tienen una correlación positiva fuerte (0.857). 
   Esto significa que tienden a moverse en la misma dirección.

3. 'Stock_A' y 'Stock_B' tienen una correlación positiva fuerte (0.823). 
   Esto significa que tienden a moverse en la misma dirección.

4. 'Volatility' y 'Stock_C' tienen una correlación positiva fuerte (0.751). 
   Esto significa que tienden a moverse en la misma dirección.

5. 'Bond_Index' y 'Stock_A' tienen una correlación negativa fuerte (-0.768). 
   Esto significa que tienden a moverse en direcciones opuestas.
```

### 3. **Excel con Resultados**
Multisheet con:
- Sheet 1: Matriz numérica completa
- Sheet 2: Detalles de insights
- Sheet 3: Estadísticas resumidas

### 4. **Base de Datos SQLite**
Almacenamiento persistente:
```sql
-- Data financiera
SELECT * FROM financial_data;

-- Resultados de análisis
SELECT * FROM analysis_results 
WHERE correlation_value > 0.7;
```

## 🔍 Descripción de Módulos

### 1. `correlation_analyzer.py`
**Clase: `CorrelationAnalyzer`**

Responsabilidades:
- Cargar datos desde CSV
- Limpiar valores nulos (4 estrategias)
- Calcular matriz de correlación de Pearson
- Obtener correlaciones entre variables
- Identificar pares con alta correlación

**Métodos principales:**
```python
analyzer = CorrelationAnalyzer()
analyzer.load_data('data/financial_data.csv')
analyzer.clean_data(strategy='mean')
corr_matrix = analyzer.calculate_correlation_matrix()
high_corr = analyzer.get_high_correlations(threshold=0.7)
```

### 2. `insights_generator.py`
**Función: `generate_insights()`**

Responsabilidades:
- Analizar matriz de correlación
- Generar descripciones textuales
- Clasificar fuerza de relaciones
- Soporte multiidioma

**Output:**
```python
[
    {
        'var1': 'Stock_A',
        'var2': 'Stock_B',
        'correlation': 0.857,
        'strength': 'fuerte',
        'direction': 'positiva',
        'insight': "Stock_A' y 'Stock_B' tienen correlación positiva fuerte..."
    },
    ...
]
```

### 3. `db_handler.py`
**Clase: `DatabaseHandler`**

Responsabilidades:
- Conectar a SQLite
- Crear tablas automáticamente
- CRUD de datos
- Context manager para seguridad

**Uso:**
```python
with DatabaseHandler('data/analysis.db') as db:
    db.create_tables()
    db.insert_data(dataframe)
    df_loaded = db.load_from_db()
```

### 4. `visualizer.py`
**Funciones de visualización**

- `plot_correlation_heatmap()`: Matriz visual
- `plot_pairplot()`: Matriz de scatter plots
- `plot_selected_correlations()`: Variables específicas
- `plot_correlation_bar()`: Ranking de correlaciones

**Ejemplo:**
```python
plot_correlation_heatmap(corr_matrix, 'output/heatmap.png')
plot_pairplot(df, columns=['Stock_A', 'Stock_B', 'Bond_Index'])
```

### 5. `exporter.py`
**Clase: `ResultsExporter`**

Responsabilidades:
- Exportación a CSV/Excel
- Formato profesional automático
- Timestamps automáticos
- Reportes de texto

**Métodos:**
```python
exporter = ResultsExporter()
exporter.export_to_csv(corr_matrix, insights)
exporter.export_to_excel(corr_matrix, insights, statistics)
exporter.export_summary_report(info, stats, insights)
```

## 🎓 Posibles Mejoras y Sugerencias para Entrevistas

Estas sugerencias te ayudarán a destacar en entrevistas técnicas:

### 1. **Agregar Tests Unitarios** ⭐⭐⭐ (Alto Impacto)
```bash
# Crear carpeta tests/
# Implementar con pytest o unittest
pytest tests/ -v --cov=src
```

**Beneficio:** Demuestra profesionalismo en calidad de código.

### 2. **Logging en Módulos** ⭐⭐ (Medio Impacto)
```python
import logging

logger = logging.getLogger(__name__)
logger.info("Datos cargados exitosamente")
logger.warning("Valores nulos detectados")
```

**Beneficio:** Imprescindible en producción.

### 3. **Type Hints Completos** ⭐⭐ (Medio Impacto)
```python
def get_correlation(self, var1: str, var2: str) -> float:
    """..."""
    pass
```

**Beneficio:** Mejor mantenibilidad y menos bugs.

### 4. **Configuración Externa** ⭐⭐ (Medio Impacto)
Crear `config.json` o `.env`:
```json
{
    "default_threshold": 0.7,
    "db_path": "data/analysis.db",
    "output_dir": "output"
}
```

### 5. **API REST con Flask** ⭐⭐⭐ (Alto Impacto)
```python
# routes.py
@app.route('/api/analyze', methods=['POST'])
def analyze():
    return jsonify(insights)
```

**Beneficio:** Transforma proyecto en servicio web empresarial.

### 6. **Correlaciones Avanzadas** ⭐⭐ (Medio Impacto)
Agregar Spearman y Kendall:
```python
corr_spearman = df.corr(method='spearman')
corr_kendall = df.corr(method='kendall')
```

### 7. **Caché de Resultados** ⭐⭐ (Medio Impacto)
```python
from functools import lru_cache

@lru_cache(maxsize=32)
def calculate_correlation_matrix(self):
    # ...
```

### 8. **Análisis de Causalidad** ⭐⭐⭐ (Alto Impacto)
Implementar con `causalnx` o `pgmpy`:
- Detectar relaciones causales, no solo correlaciones
- Diferenciar correlación de causalidad

### 9. **CI/CD Pipeline** ⭐⭐⭐ (Alto Impacto)
GitHub Actions `.github/workflows/tests.yml`:
```yaml
- name: Run tests
  run: pytest tests/ -v
```

### 10. **Documentación Interactiva** ⭐⭐ (Medio Impacto)
Generar con Sphinx:
```bash
sphinx-quickstart docs/
make html
```

### 11. **Perfilamiento de Performance** ⭐⭐ (Medio Impacto)
Benchmark con datasets grandes:
```python
import timeit
tiempo = timeit.timeit(lambda: analyzer.calculate_correlation_matrix())
```

### 12. **Docker** ⭐⭐⭐ (Alto Impacto)
Crear `Dockerfile` para reproducibilidad:
```dockerfile
FROM python:3.10-slim
COPY . /app
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

## 📈 Ejemplo de Flujo Completo

```python
# 1. Importar
from src.modules import CorrelationAnalyzer, generate_insights, ResultsExporter

# 2. Analizar
analyzer = CorrelationAnalyzer()
analyzer.load_data('data/financial_data.csv')
analyzer.clean_data(strategy='mean')
corr_matrix = analyzer.calculate_correlation_matrix()

# 3. Generar insights
insights = generate_insights(corr_matrix, threshold=0.7)

# 4. Exportar
exporter = ResultsExporter()
exporter.export_to_excel(corr_matrix, insights)
```

## 🔧 Solución de Problemas

### Error: "ModuleNotFoundError: No module named 'pandas'"
```bash
# Solución:
pip install -r requirements.txt
```

### Error: "No hay columnas numéricas"
- Verificar que el CSV contiene variables numéricas
- Revisar formato del archivo (delimitador correcto)

### Visualizaciones no se generan
```bash
# Asegurar carpeta output/ existe
mkdir output
```

### Base de datos no se crea
- Verificar permisos de escritura en `data/`
- Eliminar `data/analysis.db` y recrear

## 📝 Git & Control de Versiones

### Inicializar repositorio (primer uso)
```bash
git init
git add .
git commit -m "Proyecto inicial: análisis de correlación"
```

### Flujo de desarrollo estándar
```bash
# Crear rama feature
git checkout -b feature/nueva-mejora

# Hacer cambios y commit
git commit -m "Agregar soporte para correlación Spearman"

# Merge a main
git checkout main
git merge feature/nueva-mejora
```

### .gitignore ya configurado para:
- `__pycache__/` - Archivos compilados
- `*.pyc` - Bytecode Python
- `.venv/` - Entornos virtuales
- `*.db` - Bases de datos locales
- `output/` - Resultados generados
- `.env` - Variables de entorno

## 📜 Licencia

Este proyecto está bajo licencia **MIT**. Consulta [LICENSE](LICENSE) para más detalles.

## 👨‍💼 Metadata del Proyecto

- **Versión:** 1.0.0
- **Versión Python:** 3.8+
- **Autor:** Developer
- **Fecha:** 2024
- **Estado:** Activo

## 📞 Soporte y Contacto

Para preguntas o issues:
1. Revisar [troubleshooting](#-solución-de-problemas)
2. Abrir GitHub Issue con detalles
3. Incluir salida de error y Python version

## 🙏 Agradecimientos

- Comunidad de Python
- Pandas, seaborn, matplotlib teams
- Inspiración en mejores prácticas de ciencia de datos

---

**¡Hecho con ❤️ para analistas de datos y desarrolladores Python!**

*Última actualización: Marzo 2024*
