import requests
import random
from PIL import Image
from io import BytesIO
from PIL import ImageDraw, ImageFont
import textwrap

# URL de la API de memes
MEME_API_URL = "https://api.imgflip.com/get_memes"

def obtener_imagen_meme():
    """Descarga una imagen de meme aleatoria."""
    response = requests.get(MEME_API_URL)
    if response.status_code == 200:
        data = response.json()
        memes = data["data"]["memes"]
        meme = random.choice(memes)  # Elegimos un meme aleatorio
        return meme["url"]
    else:
        print("Error al obtener memes.")
        return None

# Prueba descargando la URL de un meme
meme_url = obtener_imagen_meme()
print("Meme seleccionado:", meme_url)


def descargar_meme(url, nombre_archivo="meme.jpg"):
    """Descarga una imagen de meme desde una URL y la guarda."""
    response = requests.get(url)
    if response.status_code == 200:
        with open(nombre_archivo, "wb") as file:
            file.write(response.content)
        print(f"Imagen guardada como {nombre_archivo}")
        return nombre_archivo
    else:
        print("Error al descargar la imagen.")
        return None

# Descargar el meme
archivo_meme = None
if meme_url:
    archivo_meme = descargar_meme(meme_url)

def agregar_texto(imagen_path, texto, output_path="meme_final.jpg"):
    """Añade texto personalizado sobre una imagen."""
    img = Image.open(imagen_path)
    draw = ImageDraw.Draw(img)
    
    # Cargar fuente (Asegúrate de tener Arial o usa otra fuente como DejaVuSans.ttf)
    try:
        font = ImageFont.truetype("arial.ttf", 30)  # Windows
    except:
        font = ImageFont.load_default()  # Linux/Mac

    # Dividir texto en líneas para que no sea muy largo
    max_ancho = img.width - 40
    lineas = textwrap.wrap(texto, width=25)

    # Posición del texto
    x, y = 20, 20  # Arriba izquierda

    for linea in lineas:
        draw.text((x, y), linea, font=font, fill="white", stroke_width=2, stroke_fill="black")
        y += 40  # Espaciado entre líneas

    img.save(output_path)
    print(f"Meme generado y guardado como {output_path}")

# 📝 Pedir al usuario que ingrese el texto del meme
texto_meme = input("Escribe tu frase para el meme: ")

# Si ya descargamos el meme, agregamos el texto
if archivo_meme and texto_meme:
    agregar_texto(archivo_meme, texto_meme)
