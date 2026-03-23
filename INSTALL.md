# 🚀 Guía de Instalación Paso a Paso

## Requisitos del Sistema

- **Python 3.8+** (idealmente 3.10 o 3.11)
- **pip** (comes with Python)
- **Git** (opcional, recomendado)

---

## 🪟 INSTALACIÓN EN WINDOWS

### Opción 1: Instalación Manual (Recomendado)

#### Paso 1: Instalar Python

1. Ir a https://www.python.org/downloads/
2. Descargar "Python 3.11.7" (o versión más reciente)
3. **IMPORTANTE**: Marcar ☑️ "Add Python to PATH"
4. Hacer clic en "Install Now"
5. Esperar a que termine la instalación

#### Paso 2: Verificar la instalación

Abrir PowerShell o CMD y ejecutar:

```powershell
python --version
pip --version
```

Deberías ver versiones de salida, ej: `Python 3.11.7`

#### Paso 3: Navegar a la carpeta del proyecto

```powershell
cd "C:\Users\andre\OneDrive\Desktop\correlation-analysis"
```

#### Paso 4: Crear entorno virtual

```powershell
python -m venv venv
```

#### Paso 5: Activar el entorno virtual

```powershell
# En PowerShell:
.\venv\Scripts\Activate.ps1

# Si da error de restricción de ejecución:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Luego ejecutar de nuevo:
.\venv\Scripts\Activate.ps1
```

Verás algo como: `(venv) PS C:\...>`

#### Paso 6: Instalar dependencias

```powershell
pip install -r requirements.txt
```

Esto instalará:
- pandas 2.1.4
- numpy 1.24.3
- seaborn 0.13.0
- matplotlib 3.8.2
- openpyxl 3.1.1
- scipy 1.11.4

#### Paso 7: Verificar instalación

```powershell
python -c "import pandas, seaborn, matplotlib; print('✓ Todas las dependencias OK')"
```

---

## 🐧 INSTALACIÓN EN LINUX/MacOS

### Paso 1: Instalar Python (si no está instalado)

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3.10 python3-pip python3.10-venv
```

**MacOS (con Homebrew):**
```bash
brew install python@3.11
```

### Paso 2: Navegar a la carpeta

```bash
cd ~/Desktop/correlation-analysis
```

### Paso 3: Crear entorno virtual

```bash
python3 -m venv venv
```

### Paso 4: Activar el entorno

```bash
source venv/bin/activate
```

### Paso 5: Instalar dependencias

```bash
pip install -r requirements.txt
```

### Paso 6: Verificar

```bash
python -c "import pandas, seaborn, matplotlib; print('✓ OK')"
```

---

## ✅ PRONTA VERIFICACIÓN

Después de la instalación, verifica que todo funciona:

### Test 1: Importar módulos

```powershell
python -c "from src.modules import CorrelationAnalyzer; print('✓ CorrelationAnalyzer importado')"
```

### Test 2: Ver datos de ejemplo

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/financial_data.csv'); print(f'✓ CSV cargado: {df.shape}')"
```

### Test 3: Ejecutar análisis simple

```powershell
python main.py
```

Debería mostrar menú interactivo y comenzar el análisis.

---

## 🔧 PROBLEMAS COMUNES Y SOLUCIONES

### Problema 1: "python: no se encuentra el comando"

**Solución:**
1. Verificar que Python está instalado: https://www.python.org
2. **Importante:** Marcar "Add Python to PATH" durante la instalación
3. Reiniciar PowerShell/CMD después de instalar
4. Si ya instalaste, desinstalar y reinstalar

### Problema 2: "pip: no se encuentra el comando"

**Solución:**
```powershell
# Usar python -m pip en lugar de pip
python -m pip install pandas
```

### Problema 3: "ModuleNotFoundError: No module named 'pandas'"

**Solución:**
```powershell
# Asegurar que estás dentro del entorno virtual
# En PowerShell verás: (venv) PS C:\...>

# Si no ves (venv), ejecutar:
.\venv\Scripts\Activate.ps1

# Luego instalar:
pip install -r requirements.txt
```

### Problema 4: "Set-ExecutionPolicy : No tiene permiso"

**Solución:**
```powershell
# Usar CMD en lugar de PowerShell para activar
cmd
venv\Scripts\activate.bat
```

### Problema 5: Matplotlib no muestra gráficos

**Solución (normal - el script guarda PNG, no muestra pantalla):**

Los gráficos se guardan en `output/` como archivos PNG.

Abrir con tu visor de imágenes:
```powershell
start output/correlation_heatmap.png
```

---

## 📦 LISTA DE DEPENDENCIAS

```
pandas==2.1.4          # Manipulación de datos
numpy==1.24.3          # Cálculos numéricos
seaborn==0.13.0        # Visualizaciones estadísticas
matplotlib==3.8.2      # Gráficos
scipy==1.11.4          # Funciones científicas
openpyxl==3.1.1        # Exportación a Excel
```

**Tamaño total:** ~300-400 MB

---

## 🚀 PRIMERA EJECUCIÓN

Una vez instaladas las dependencias:

```powershell
# Abrir PowerShell en la carpeta del proyecto
cd "C:\Users\andre\OneDrive\Desktop\correlation-analysis"

# Activar entorno (si no está activo)
.\venv\Scripts\Activate.ps1

# Ejecutar el análisis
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
```

---

## 📚 COMANDOS ÚTILES DESPUÉS DE INSTALAR

```powershell
# Ver qué packages están instalados
pip list

# Actualizar pip
python -m pip install --upgrade pip

# Desactivar entorno virtual (cuando termines)
deactivate

# Exportar dependencias (para otros)
pip freeze > requirements.txt

# Instalar package adicional
pip install nombre_package

# Desinstalar entorno virtual (cuando quieras limpiar)
rmdir /s venv
```

---

## 🎯 SIGUIENTE PASO

Una vez que la instalación sea exitosa:

1. Lee [README.md](README.md) para entender el proyecto
2. Ejecuta `python main.py` para ver el análisis en acción
3. Revisa los archivos generados en `output/`
4. Explora los módulos en `src/modules/`

---

## ❓ ¿NECESITAS AYUDA?

Si tienes problemas:

1. **Verificar versión de Python:** `python --version` (debe ser 3.8+)
2. **Restaurar a lo básico:** Eliminar `venv` y crear de nuevo
3. **Limpiar caché:** `pip cache purge`
4. **Reinstalar todo:**
   ```powershell
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

---

**¡Ahora estás listo para analizar correlaciones!** 🎉
