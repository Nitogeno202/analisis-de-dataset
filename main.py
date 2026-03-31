import pandas as pd
import matplotlib.pyplot as plt
import ast  # evalua texto seguro. 

df = pd.read_csv('imdb_top_250_movies_clean.csv')

#Funcion 1
def convertir_a_lista(texto):
    try:
        return ast.literal_eval(texto)
    except:
        return []   # si falla, devolvemos lista vacía

df['genres'] = df['genres'].apply(convertir_a_lista)


# ordenamos la tabla por 'num_votes', de mayor a menor
top_votadas = df.sort_values(by='num_votes', ascending=False)

# pedimos que muestre en la consola numero de votos y el titulo de las 10 primeras
print(top_votadas[['title', 'num_votes']].head(10))

# elegimos las primeras 10 del top devuelta
top10 = top_votadas.head(10)

# Creamos un gráfico
plt.figure(figsize=(10, 6))          # Tamaño del gráfico (ancho, alto)
plt.barh(top10['title'], top10['num_votes'], color='skyblue')  # barras horizontales
plt.xlabel('Número de votos')
plt.title('Top 10 películas más votadas en IMDb')
plt.gca().invert_yaxis()              # Para que la primera aparezca arriba
plt.tight_layout()                    # Ajusta márgenes
plt.show()
plt.savefig('grafico.png')   # guarda la figura en un archivo