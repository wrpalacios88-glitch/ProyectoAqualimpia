"""
PROYECTO AQUALIMPIA S.A

**CARGAR LIBRERIAS**
"""

try:
    import pandas as pd
    import numpy as np
    import seaborn as sns
    import tkinter as tk
    from tkinter import scrolledtext
    import matplotlib
    plt = None
    for backend in ['TkAgg', 'Qt5Agg', 'Qt4Agg', 'WXAgg', 'MacOSX', 'Agg']:
        try:
            matplotlib.use(backend, force=True)
            import matplotlib.pyplot as plt
            break
        except Exception:
            plt = None
            continue
    if plt is None:
        raise ImportError('No se pudo inicializar ningún backend de matplotlib')
except ImportError as exc:
    print('Error de importación:', exc)
    print('Instala las dependencias necesarias con: pip install pandas numpy matplotlib seaborn openpyxl')
    raise

"""**CARGAR DATASET**"""

df = pd.read_excel("dataset_set_A_aguas_residuales.xlsx")

"""**EXPLORACION INICIAL**"""

# Mostrar solo los 10 primeros datos en pantalla
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 10000)
pd.set_option('display.max_colwidth', None)

top10 = df.head(10)

# Mostrar los 10 primeros datos en una interfaz gráfica
try:
    root = tk.Tk()
    root.title('Aqualimpia - Primeros 10 registros')
    root.geometry('1200x450')
    text = scrolledtext.ScrolledText(root, wrap='none', font=('Consolas', 10))
    text.pack(fill='both', expand=True)
    text.insert('end', top10.to_string(index=False))
    text.configure(state='disabled')
    root.mainloop()
except Exception as exc:
    print('No se pudo abrir la interfaz gráfica:', exc)
    print(top10.to_string(index=False))

df.info()
print(top10.describe().to_string())

# Guardar los 10 primeros datos en un archivo de texto
with open('primeros_10_datos.txt', 'w', encoding='utf-8') as f:
    f.write(top10.to_string(index=False))

print('\nLos primeros 10 datos también se guardaron en primeros_10_datos.txt')

"""**LIMPIEZA DE DATOS**"""

# Convertir fecha
df['fecha_registro'] = pd.to_datetime(df['fecha_registro'])

# Eliminar duplicados
df = df.drop_duplicates()

# Revisar nulos
print(df.isnull().sum())

"""**CREAR KPI DE EFICIENCIA**"""

df['eficiencia_DBO'] = (
    (df['DBO_entrada_mg_L'] - df['DBO_salida_mg_L'])
    / df['DBO_entrada_mg_L']
) * 100

"""ESTADISTICAS POR PLANTA"""

resumen_plantas = df.groupby('planta')[[
    'caudal_entrada_m3_d',
    'DBO_entrada_mg_L',
    'DBO_salida_mg_L',
    'eficiencia_DBO',
    'energia_aeracion_kWh'
]].mean()

print(resumen_plantas)

"""**VISUALIZACION**"""

# Eficiencia promedio por planta
plt.figure(figsize=(10,6))
sns.barplot(
    data=df,
    x='planta',
    y='eficiencia_DBO'
)

plt.title('Eficiencia promedio por planta')
plt.xticks(rotation=45)
plt.show()

# Relación DBO entrada/salida
plt.figure(figsize=(8,6))
sns.scatterplot(
    data=df,
    x='DBO_entrada_mg_L',
    y='DBO_salida_mg_L',
    hue='cumplimiento_norma'
)

plt.title('DBO Entrada vs DBO Salida')
plt.show()

# Tendencia temporal
plt.figure(figsize=(12,6))

df.groupby('fecha_registro')[
    'DBO_salida_mg_L'
].mean().plot()

plt.title('Tendencia DBO salida')
plt.ylabel('mg/L')
plt.show()

"""**CREACION Y EXPORTACION DE ARCHIVOS**"""

# Archivo operaciones
operaciones = df[[
    'fecha_registro',
    'planta',
    'caudal_entrada_m3_d',
    'DBO_entrada_mg_L',
    'DBO_salida_mg_L',
    'energia_aeracion_kWh',
    'lodos_generados_kg_d',
    'eficiencia_DBO'
]]

operaciones.to_excel(
    'reporte_operaciones.xlsx',
    index=False
)

# Archivo gestión ambiental
ambiental = df[[
    'fecha_registro',
    'planta',
    'DBO_salida_mg_L',
    'cumplimiento_norma'
]]

ambiental.to_excel(
    'reporte_ambiental.xlsx',
    index=False
)

print("Archivos generados correctamente")

"""**DATA SET PROCESADO**"""

df.to_excel(
    'dataset_procesado.xlsx',
    index=False
)

print("\nProceso finalizado correctamente")