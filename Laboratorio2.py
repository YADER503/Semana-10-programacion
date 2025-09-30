# Importar librerías
import pandas as pd
import numpy as np

# Cargar el archivo CSV desde la ruta completa
df = pd.read_csv(r"C:\Users\yader\Desktop\Semana 10 programacion\StudentsPerformance.csv")

# Separador visual
def separador(titulo):
    print("\n" + "="*60)
    print(f"{titulo.center(60)}")
    print("="*60)

# 1. Resumen estadístico
separador("📊 RESUMEN ESTADÍSTICO")
print(df.describe().to_string())

# 2. Tipos de datos por columna
separador("🔍 TIPOS DE DATOS POR COLUMNA")
print(df.dtypes.to_string())

# 3. Primeros y últimos registros
separador("👀 PRIMEROS 5 REGISTROS")
print(df.head().to_string(index=False))

separador("👀 ÚLTIMOS 5 REGISTROS")
print(df.tail().to_string(index=False))

# 4. Ordenar por puntaje de matemáticas
separador("🏅 ESTUDIANTES ORDENADOS POR PUNTAJE EN MATEMÁTICAS (DESC)")
print(df.sort_values(by="math score", ascending=False).head(10).to_string(index=False))

# 5. Medidas estadísticas sobre 'math score'
math_mean = np.mean(df["math score"])
math_median = np.median(df["math score"])
math_std = np.std(df["math score"])

separador("📐 MEDIDAS ESTADÍSTICAS DE 'MATH SCORE'")
print(f"Media:              {math_mean:.2f}")
print(f"Mediana:            {math_median:.2f}")
print(f"Desviación estándar:{math_std:.2f}")