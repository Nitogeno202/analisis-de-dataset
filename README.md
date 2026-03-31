# Análisis de las películas más votadas de IMDb

Este es mi primer proyecto usando **pandas** y **matplotlib**.  
He analizado el dataset `imdb_top_250_movies_clean.csv` (Top 250 de IMDb) y he creado un gráfico con las 10 películas con mayor número de votos.

## 📊 ¿Qué hace el script?

- Lee el archivo CSV con `pandas`.
- Convierte la columna `genres` de texto a lista de Python (para futuros análisis).
- Ordena las películas por `num_votes` (cantidad de votos) de mayor a menor.
- Selecciona las 10 primeras.
- Genera un gráfico de barras horizontales con `matplotlib`.
- Guarda la imagen como `grafico.png`.

## 🛠️ Herramientas utilizadas

- **Python 3**
- **pandas** – manejo y análisis de datos
- **matplotlib** – visualización de datos

## 🚀 Cómo ejecutarlo

1. Asegúrate de tener instaladas las librerías necesarias:
   ```bash
   pip install pandas matplotlib
2. Coloca el archivo imdb_top_250_movies_clean.csv en la misma carpeta que el script.

    
3. Ejecuta el script:
```bash
python main.py
