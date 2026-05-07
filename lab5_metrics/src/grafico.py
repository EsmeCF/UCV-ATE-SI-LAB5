"""
import cv2
import matplotlib.pyplot as plt

# Leer imagen en escala de grises
imagen = cv2.imread("data/Harry.jpg", 0)

# Crear histograma
plt.hist(imagen.flatten(), bins=50)

plt.title("Histograma de Imagen")
plt.xlabel("Intensidad de píxeles")
plt.ylabel("Frecuencia")

plt.show()
"""
import cv2
import matplotlib.pyplot as plt

# Leer imagen en escala de grises
imagen = cv2.imread("data/Bella_personaje.jpg", 0)

# Crear histograma
plt.hist(imagen.flatten(), bins=50)

# Título y etiquetas
plt.title("Histograma de la Figura 2")
plt.xlabel("Intensidad de píxeles")
plt.ylabel("Frecuencia")

# Mostrar gráfico
plt.show()