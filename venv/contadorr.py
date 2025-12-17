# Programa sencillo: cuenta cuántas palabras hay en un archivo de texto y muestra las más repetidas.
#con funciones bien definidas
import re
from collections import Counter


class ContadorDePalabras:
    """Clase para contar palabras en un archivo de texto."""
    
    def __init__(self):
        self.texto = ""
        self.palabras = []
    
    def leer_archivo(self, ruta_archivo):
        """
        Lee el contenido de un archivo de texto.
        
        Args:
            ruta_archivo (str): Ruta del archivo a leer
            
        Returns:
            bool: True si se leyó correctamente, False si hubo error
        """
        # Quita los espacios y comillas por si acaso el usuario las pone.
        ruta_limpia = ruta_archivo.strip().strip('"').strip("'")
        
        # Intenta abrir el archivo que indicó el usuario.
        # Si no existe, avisa y termina el programa.
        try:
            with open(ruta_limpia, "r", encoding="utf-8") as f:
                self.texto = f.read()
            return True
        except FileNotFoundError:
            print("El archivo especificado no existe.")
            return False
        except Exception as e:
            print(f"Error al leer el archivo: {e}")
            return False
    
    def contar_palabras(self):
        """
        Cuenta las palabras en el texto y las más frecuentes.
        
        Returns:
            tuple: (total_palabras, mas_comunes) donde mas_comunes es una lista de tuplas (palabra, frecuencia)
        """
        # Busca todas las palabras en el texto y las pone en minúsculas para que 'Hola' y 'hola' cuenten igual.
        self.palabras = re.findall(r"\w+", self.texto.lower())
        
        # Cuenta cuántas palabras encontró en total.
        total_palabras = len(self.palabras)
        
        # Ahora cuenta cuántas veces aparece cada palabra
        contador = Counter(self.palabras)
        # Saca solo las 5 palabras que más se repiten y cuántas veces salen
        mas_comunes = contador.most_common(5)
        
        return total_palabras, mas_comunes


# Programa principal
if __name__ == "__main__":
    # Pide al usuario la ruta del archivo que quiere analizar.
    archivo = input("Introduce la ruta del archivo de texto: ")
    
    # Crea una instancia del contador
    contador = ContadorDePalabras()
    
    # Lee el archivo
    if contador.leer_archivo(archivo):
        # Cuenta las palabras
        total_palabras, mas_comunes = contador.contar_palabras()
        
        # Muestra los resultados
        print(f"Total palabras: {total_palabras}")
        print("Palabras maas frecuentes:")
        # Se imprime cada una de las 5 palabras más frecuentes junto con su cantidad.
        for palabra, freq in mas_comunes:
            print(f"{palabra}: {freq}")
    else:
        exit(1)

