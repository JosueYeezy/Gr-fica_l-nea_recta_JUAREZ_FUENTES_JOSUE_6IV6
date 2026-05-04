"""
JUÁREZ FUENTES JOSUÉ
Este archivo es la parte gráfica de la tarea en donde solo mandé a llamar las funciones trabajadas en logicagraficas.py
"""
#importamos las librerias a usar e importamos el archivo de logica para poder mandar a llamar la función
#de graficar
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from logicagraficas import graficar_funcion

# esto es meramente visual y tiene que ver con la ventana que emergue
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

#creamos la clase app que es un objeto de customtkinter
class App(ctk.CTk):
    def __init__(self): #ponemos el constructor que hara que se ejecute automaticmante al momento de crear la ventana
        super().__init__()#otro inicializador pero esta vez para customtkinter

        #titulos y aspecto de la ventana 
        self.title("Graficador de funciones lineales")
        self.geometry("900x600")

        self.canvas_matplotlib = None #esto es una variable para poder guardar la gráfica
        #se indica como none porque pues la ventana no empieza con alguna gráfica

        self._construir_ui()#manda a llamar al método de la interfaz gráfica

    def _construir_ui(self): #definimos a la función encargada de la construcción visual de la ventana
        # Definimos 2 columnas y una sola fila
        #Una columna es la de los botones y la otra es el espacio para la gráfica, 
        #en este caso hice que la de los botones no se pudiese cambiar de tamaño pero la de la gráfica si
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        #se mandan a llamar los otros métodos de la interfaz
        self._panel_controles()
        self._panel_grafica()

    #todo lo relacionado a la columna de los botones
    def _panel_controles(self): #definimos método
        #características de la ventana
        panel = ctk.CTkFrame(self, width=260, corner_radius=0)
        #posicionamiento de la columna y el sticky es para que abarque todo el espacio en cuanto a lo largo
        panel.grid(row=0, column=0, sticky="ns")
        #esto hace que customtkinter no ajuste el tamaño de la columna con respecto a los objetos que tiene dentro, ya que 
        #por defecto lo hace
        panel.grid_propagate(False)

        #etiqueta y carcterísticas
        ctk.CTkLabel(
            panel,
            text="f(x) = mx + b",
            font=("Arial", 20, "bold"),
        ).pack(pady=(30, 20))

        #campo de texto para la variable "m"
        ctk.CTkLabel(panel, text="Pendiente (m)", font=("Arial", 13)).pack(anchor="w", padx=24) #pequeña etiqueta para indicar que es
        #lo que hay que meter y enq ue variable se va a guardar 
        self.entry_m = ctk.CTkEntry(panel, placeholder_text="Ej: 2", width=210) #definimos el campo de texto
        self.entry_m.pack(padx=24, pady=(4, 16))

        #campo de texto para la variable "m"
        ctk.CTkLabel(panel, text="Término independiente (b)", font=("Arial", 13)).pack(anchor="w", padx=24)#pequeña etiqueta para indicar que es
        #lo que hay que meter y enq ue variable se va a guardar 
        self.entry_b = ctk.CTkEntry(panel, placeholder_text="Ej: -1", width=210) #definimos el campo de texto
        self.entry_b.pack(padx=24, pady=(4, 24))

        #botón para hacer la gráfica
        ctk.CTkButton(
            panel,
            text="Graficar",
            width=210,
            command=self.graficar,
        ).pack(padx=24, pady=(0, 10)) #definimos el botón y sus características y manda a llamar el método de graficar (esta más abajo)

        #botón para limpiar el espacio de la gráfica
        ctk.CTkButton(
            panel,
            text="Limpiar",
            width=210,
            fg_color="transparent",
            border_width=1,
            text_color=("gray10", "gray90"),
            command=self.limpiar,
        ).pack(padx=24)  #definimos el botón y sus características y manda a llamar el método de limpiar (esta más abajo)

        #características del texto de descripción que se hizo en la parte lógica
        self.lbl_mensaje = ctk.CTkLabel(
            panel,
            text="",
            font=("Arial", 12),
            wraplength=210,
            justify="center",
        )
        self.lbl_mensaje.pack(padx=24, pady=20)

    #todo lo relacionado a la columna de la gráfica
    #definimos la función encargada de lo visual de esta columna y ponemos sus característcias
    def _panel_grafica(self):
        self.frame_grafica = ctk.CTkFrame(self, corner_radius=0, fg_color="white")
        self.frame_grafica.grid(row=0, column=1, sticky="nsew") #aqui ahora en vez de usar ns, se usa nsew, para indicar que se va 
        #a abarcar el espacio en caso de agrandarse, en las 4 direcciones
        
        #configuración de posicion y de ocupación de espacio de columna y fila del espacio de la gráfica
        self.frame_grafica.grid_rowconfigure(0, weight=1)
        self.frame_grafica.grid_columnconfigure(0, weight=1)

        #texto de referencia en el espacio
        self.lbl_placeholder = ctk.CTkLabel( #definimos el label y sus características)
            self.frame_grafica,
            text="La gráfica aparecerá aquí",
            font=("Arial", 14),
            text_color="gray",
        )
        self.lbl_placeholder.place(relx=0.5, rely=0.5, anchor="center")

    #MÉTODOS QUE SE USARON

    #la función para el botón de graficar
    def graficar(self): #se define 

        #se obtienen los valores introducidos por el usario en los campos de texto
        m = self.entry_m.get()
        b = self.entry_b.get()

        #manda a llamar el método de graficar funcion de la parte lógica del archivo y obtiene el grafo y el texto de referencia
        fig, mensaje = graficar_funcion(m, b)

        if fig is None:
            # mostramos en caso de error un texto en rojo
            self.lbl_mensaje.configure(text=mensaje, text_color="red")
            return

        #características del texto que sirve como validación de variables
        self.lbl_mensaje.configure(text=mensaje, text_color="green")

        #esto destruye la gráfica anterior en caso de existir una para poner la nueva
        if self.canvas_matplotlib:
            self.canvas_matplotlib.get_tk_widget().destroy()

        #hacemos que cuando se grafique, se oculte la label que existía cuando no había gráfica
        self.lbl_placeholder.place_forget()

        #convertimos la gráfica e matplotlib en un widget de tkinter para poder mostrarla
        canvas = FigureCanvasTkAgg(fig, master=self.frame_grafica)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, sticky="nsew")
        #guardamos en una variable para posteriormente poder destruir dicho widget
        self.canvas_matplotlib = canvas

    #MÉTODO DE LIMPIAR O BORRAR
    def limpiar(self): #definimos método

        #hacemos que borre el texto/numeros introducidos en los campos de texto de inicio a fin
        self.entry_m.delete(0, "end")
        self.entry_b.delete(0, "end")
        #elimina el mensaje de error o de descripcion que había previamente
        self.lbl_mensaje.configure(text="")

        #se destruye una gráfica en caso de haber alguna mostrándose y se limpia la variable donde se guardaba la grafica
        #para resetear procesos
        if self.canvas_matplotlib:
            self.canvas_matplotlib.get_tk_widget().destroy()
            self.canvas_matplotlib = None

        #se vuelve a mostrar el texto que habia cuando no hay o se muestra alguna gráfica
        self.lbl_placeholder.place(relx=0.5, rely=0.5, anchor="center")

#corremos el programa jejeej
if __name__ == "__main__":
    app = App() #crea el objeto de ventana y se contruye toda la interfaz
    app.mainloop()