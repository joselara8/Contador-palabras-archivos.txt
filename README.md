# Contador de Palabras

Programa sencillo en Python que cuenta cuántas palabras hay en un archivo de texto y muestra las 5 palabras más repetidas.

## 📋 Características

- ✅ Cuenta el total de palabras en un archivo de texto
- ✅ Muestra las 5 palabras más frecuentes con su conteo
- ✅ Permite analizar múltiples archivos en una sola sesión
- ✅ Interfaz de consola simple e intuitiva
- ✅ Soporte para archivos con codificación UTF-8
- ✅ Ejecutable disponible para Windows (.exe)

## 🚀 Instalación

### Opción 1: Usar el ejecutable (Recomendado)

1. Descarga el archivo `contadorr.exe` desde la carpeta `dist/`
2. Ejecuta el archivo directamente (no requiere Python instalado)

### Opción 2: Ejecutar desde código fuente

1. Asegúrate de tener Python 3.x instalado
2. Clona o descarga este repositorio
3. (Opcional) Crea un entorno virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
4. Ejecuta el script:
   ```bash
   python contadorr.py
   ```

## 💻 Uso

1. Ejecuta el programa (`contadorr.exe` o `python contadorr.py`)
2. Introduce la ruta completa del archivo de texto que deseas analizar
   - Ejemplo: `C:\Users\Usuario\Documentos\mi_archivo.txt`
   - También puedes arrastrar el archivo a la consola (en algunos terminales)
3. El programa mostrará:
   - El total de palabras encontradas
   - Las 5 palabras más frecuentes con su cantidad de repeticiones
4. Después de ver los resultados:
   - Presiona **Enter** para analizar otro archivo
   - Presiona **Esc** para salir del programa

### Ejemplo de salida

```
Introduce la ruta del archivo de texto: ejemplo.txt
Total palabras: 150
Palabras maas frecuentes:
el: 25
la: 18
de: 15
y: 12
en: 10

Pulsa Enter para analizar otro archivo o Esc para salir...
```

## 📁 Estructura del Proyecto

```
contador_palabras/
├── contadorr.py          # Código fuente principal
├── contador.py           # Versión alternativa (sin clases)
├── dist/                 # Ejecutable generado (.exe)
├── build/                # Archivos temporales de compilación
├── venv/                 # Entorno virtual (no incluido en Git)
└── README.md             # Este archivo
```

## 🔧 Requisitos

- **Python 3.x** (si ejecutas desde código fuente)
- **Windows** (para el ejecutable .exe)
- **Bibliotecas estándar de Python**:
  - `re` (expresiones regulares)
  - `collections.Counter` (conteo de elementos)
  - `msvcrt` (solo Windows, para lectura de teclas)

## 📝 Notas

- El programa convierte todas las palabras a minúsculas para el conteo (ej: "Hola" y "hola" se cuentan como la misma palabra)
- Solo cuenta palabras completas (usando `\w+` en expresiones regulares)
- Los archivos deben estar en formato de texto plano (.txt, .md, etc.)
- El programa maneja errores si el archivo no existe o no se puede leer

## 🛠️ Compilar el ejecutable

Si deseas generar tu propio ejecutable:

1. Instala PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Genera el ejecutable:
   ```bash
   pyinstaller --onefile contadorr.py
   ```

   El archivo `.exe` se creará en la carpeta `dist/`

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso libre.

## 👤 Autor

Jose Lara

---

**Versión:** 1.0  
**Última actualización:** Diciembre 2025
