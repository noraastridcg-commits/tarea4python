# ==============================================
# ANÁLISIS Y VISUALIZACIÓN - SUPERSTORE DATASET
# ==============================================

# 1. Importar librerías
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración de estilo
sns.set(style="whitegrid")

# 2. Cargar dataset
df = pd.read_csv("superstore_dataset2012.csv")

# 3. Exploración inicial
print(df.head())
print(df.info())
print(df.isnull().sum())

# Convertir fechas si es necesario
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'])

# ==============================================
# 4. GRÁFICOS UNIVARIANTES (MATPLOTLIB)
# ==============================================

plt.figure()
plt.hist(df['Sales'], bins=30)
plt.title('Distribución de Ventas')
plt.xlabel('Ventas')
plt.ylabel('Frecuencia')

# Conclusión:
# Permite identificar si las ventas están concentradas en valores bajos o altos.

# ==============================================
# 5. GRÁFICOS UNIVARIANTES (SEABORN)
# ==============================================

plt.figure()
sns.boxplot(x='Category', y='Sales', data=df)
plt.title('Distribución de Ventas por Categoría')

# Conclusión:
# Permite detectar valores atípicos y comparar la dispersión entre categorías.

# ==============================================
# 6. GRÁFICOS BIVARIANTES (MATPLOTLIB)
# ==============================================

plt.figure()
plt.scatter(df['Sales'], df['Profit'])
plt.title('Ventas vs Beneficio')
plt.xlabel('Ventas')
plt.ylabel('Beneficio')

# Conclusión:
# Se analiza la relación entre ventas y beneficios.

# ==============================================
# 7. GRÁFICOS BIVARIANTES (SEABORN)
# ==============================================

plt.figure()
sns.regplot(x='Sales', y='Profit', data=df)
plt.title('Relación entre Ventas y Beneficio (Regresión)')

# Conclusión:
# Permite ver tendencia y correlación entre variables.

# ==============================================
# 8. VISUALIZACIÓN MULTIVARIANTE (SEABORN)
# ==============================================

plt.figure()
correlation = df[['Sales', 'Profit', 'Quantity', 'Discount']].corr()
sns.heatmap(correlation, annot=True)
plt.title('Mapa de Correlación')

# Conclusión:
# Identifica relaciones fuertes entre variables numéricas.

# ==============================================
# 9. SUBPLOTS (MÚLTIPLES VISUALIZACIONES)
# ==============================================

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Histograma
axes[0,0].hist(df['Sales'], bins=20)
axes[0,0].set_title('Histograma de Ventas')

# Boxplot
sns.boxplot(x='Category', y='Profit', data=df, ax=axes[0,1])
axes[0,1].set_title('Beneficio por Categoría')

# Scatter
axes[1,0].scatter(df['Sales'], df['Profit'])
axes[1,0].set_title('Ventas vs Beneficio')

# Regplot
sns.regplot(x='Sales', y='Profit', data=df, ax=axes[1,1])
axes[1,1].set_title('Regresión Ventas-Beneficio')

fig.suptitle('Panel de Visualizaciones', fontsize=16)
plt.tight_layout()

# ==============================================
# 10. GUARDAR FIGURA
# ==============================================

plt.savefig('visualizaciones_superstore.png')

# ==============================================
# FIN DEL ANÁLISIS
# ==============================================

# Nota general:
# Este análisis permite comprender patrones de ventas, detectar relaciones entre variables
# y apoyar la toma de decisiones basada en datos.
