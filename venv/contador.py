# Programa para contar palabras en un archivo de texto sin funciones bien definidas
import re
from collections import Counter

# 1. Pedir al usuario la ruta de un archivo de texto.
archivo = input("Introduce la ruta del archivo de texto: ")
try:
    with open(archivo, "r", encoding="utf-8") as f:
        texto = f.read()
except FileNotFoundError:
    print("El archivo especificado no existe.")
    exit(1)
# 2. Separar el contenido en palabras
palabras = re.findall(r"\w+", texto.lower())

# 3. Contar número total de palabras
total_palabras = len(palabras)
print(f"Total palabras: {total_palabras}")

# 4. Mostrar las 10 palabras más frecuentes y su conteo
contador = Counter(palabras)
mas_comunes = contador.most_common(10)

print("Palabras más frecuentes:")
for palabra, freq in mas_comunes:
    print(f"{palabra}: {freq}")


