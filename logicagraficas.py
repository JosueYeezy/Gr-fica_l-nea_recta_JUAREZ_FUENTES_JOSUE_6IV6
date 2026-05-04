"""
JUÁREZ FUENTES JOSUÉ 6IV6
En este archivo se maneja toda la lógica para generar y graficar funciones lineales
de la forma f(x) = mx + b

Se valida:
- Que m y b sean números
- Que se pueda generar la gráfica correctamente

Se devuelve:
- Figura (matplotlib)
- Mensaje descriptivo
"""

#importamos librerias a utilizar
import numpy as np
import matplotlib.pyplot as plt

#parte de validación de variables
def validar_datos(m, b):
    try:
        #definimos nuestras variables a ocupar en este caso m (pendiente) y b (ordenada al origen)
        m = float(m) #convertimos lo ingresado a float
        b = float(b)
        return True, m, b
    except: 
        return False, None, None

#parte de las funciones
#definimos la función de generar función de y=mx+b
def generar_funcion(m, b):

    x = np.linspace(-100, 100, 100) #aqui decidí meter la funcion linspace porque a pesar de que existen otras
    #alternativas como range o arange, linspace llega al punto donde yo quiero mientras que 
    #arange se queda atrás y no grafica en su totalidad
    y = m * x + b
    return x, y

# parte de la gráfica
def graficar_funcion(m, b):
    #a partir de los valores introducidos en los campos de texto, generara una respuesta
    #u otra dependiendo si la vlaidación fue exitosa o no
    valido, m, b = validar_datos(m, b)

    if not valido:
        return None, "Error: m y b deben ser números válidos"

    x, y = generar_funcion(m, b)

    fig, ax = plt.subplots()

    ax.plot(x, y, color="red", label=f"f(x) = {m}x + {b}")


    # Características de los ejes (definí un límite en el eje x para que se pueda mostrar la inclinación que sufre
    #la recta, ya que si lo dejaba sin definir el límite, se veía siempre igual)
    ax.axhline(0, color="black", linewidth=1.5)
    ax.axvline(0, color="black", linewidth=1.5)
    ax.set_xlim(-10,10)

    #etiquetas o textos que van dentro de la gráfica
    ax.set_title("Función lineal")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.legend()
    ax.grid(True)

    plt.close(fig)

    #la descripción que demuestra que los datos introducidos han sido validados, este texto lo puse solo como 
    #para confirmar la selección de los valores asignados en b y m
    descripcion = (
        f"La función generada es f(x) = {m}x + {b}. "
        f"La pendiente m = {m} indica la inclinación de la recta, "
        f"mientras que b = {b} representa el punto donde corta el eje Y."
    )

    return fig, descripcion