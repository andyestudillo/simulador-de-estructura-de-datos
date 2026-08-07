import tkinter as tk

# ---------------- VENTANAS ---------------- #

def ventana_inicio():
    ventana = tk.Toplevel(root)
    ventana.title("Inicio")
    ventana.configure(bg="black")
    ventana.geometry("700x500")

    titulo = tk.Label(
        ventana,
        text="SIMULADOR DE ESTRUCTURAS DE DATOS",
        font=("Arial", 20, "bold"),
        bg="black",
        fg="white"
    )
    titulo.pack(pady=20)

    descripcion = tk.Label(
        ventana,
        text="Bienvenido.\n\nEste simulador muestra información sobre\n"
             "estructuras de datos, métodos de ordenamiento\n"
             "y métodos de búsqueda.",
        font=("Arial", 13),
        bg="black",
        fg="white",
        justify="center"
    )
    descripcion.pack(pady=20)


# ---------- Función para mostrar/ocultar ----------

def alternar(widget):
    if widget.winfo_viewable():
        widget.pack_forget()
    else:
        widget.pack(pady=5)


# ---------------- ESTRUCTURAS ---------------- #

def ventana_estructuras():

    ventana = tk.Toplevel(root)
    ventana.title("Estructuras")
    ventana.geometry("800x650")
    ventana.configure(bg="black")

    titulo = tk.Label(
        ventana,
        text="ESTRUCTURAS DE DATOS",
        font=("Arial",20,"bold"),
        bg="black",
        fg="white"
    )
    titulo.pack(pady=10)

    datos = {

        "Pilas":
        "Estructura LIFO (Last In First Out).\n"
        "El último elemento agregado es el primero en salir.",

        "Colas":
        "Estructura FIFO (First In First Out).\n"
        "El primer elemento en entrar es el primero en salir.",

        "Listas":
        "Colección ordenada de elementos.\n"
        "Permite insertar y eliminar elementos fácilmente.",

        "Árboles":
        "Estructura jerárquica formada por nodos.\n"
        "Muy utilizada en bases de datos y sistemas de archivos.",

        "Arreglos":
        "Conjunto de elementos almacenados en posiciones consecutivas.\n"
        "Permite acceso rápido mediante índices."
    }

    for nombre, descripcion in datos.items():

        texto = tk.Label(
            ventana,
            text=descripcion,
            bg="black",
            fg="white",
            font=("Arial",11),
            justify="left"
        )

        boton = tk.Button(
            ventana,
            text=nombre,
            width=30,
            bg="gray20",
            fg="white",
            command=lambda t=texto: alternar(t)
        )

        boton.pack(pady=5)


# ---------------- ORDENAMIENTO ---------------- #

def ventana_ordenamiento():

    ventana = tk.Toplevel(root)
    ventana.title("Métodos de Ordenamiento")
    ventana.geometry("800x650")
    ventana.configure(bg="black")

    titulo = tk.Label(
        ventana,
        text="MÉTODOS DE ORDENAMIENTO",
        font=("Arial",20,"bold"),
        bg="black",
        fg="white"
    )

    titulo.pack(pady=10)

    datos = {

        "Burbuja":
        "Compara elementos consecutivos e intercambia sus posiciones.\n"
        "Es sencillo pero poco eficiente.",

        "Quicksort":
        "Selecciona un pivote y divide la lista.\n"
        "Es uno de los algoritmos más rápidos.",

        "Shellsort":
        "Mejora el método de inserción utilizando saltos.\n"
        "Reduce el número de comparaciones.",

        "Mezcla Directa":
        "También conocido como Merge Sort.\n"
        "Divide la lista en partes y luego las combina ordenadamente."
    }

    for nombre, descripcion in datos.items():

        texto = tk.Label(
            ventana,
            text=descripcion,
            bg="black",
            fg="white",
            font=("Arial",11),
            justify="left"
        )

        boton = tk.Button(
            ventana,
            text=nombre,
            width=30,
            bg="gray20",
            fg="white",
            command=lambda t=texto: alternar(t)
        )

        boton.pack(pady=5)


# ---------------- BUSQUEDA ---------------- #

def ventana_busqueda():

    ventana = tk.Toplevel(root)
    ventana.title("Métodos de Búsqueda")
    ventana.geometry("800x650")
    ventana.configure(bg="black")

    titulo = tk.Label(
        ventana,
        text="MÉTODOS DE BÚSQUEDA",
        font=("Arial",20,"bold"),
        bg="black",
        fg="white"
    )

    titulo.pack(pady=10)

    datos = {

        "Secuencial":
        "Busca elemento por elemento hasta encontrar el dato.",

        "Binaria":
        "Funciona únicamente con listas ordenadas.\n"
        "Divide el conjunto en dos partes.",

        "Hash":
        "Utiliza una función hash para acceder rápidamente a los datos."
    }

    for nombre, descripcion in datos.items():

        texto = tk.Label(
            ventana,
            text=descripcion,
            bg="black",
            fg="white",
            font=("Arial",11),
            justify="left"
        )

        boton = tk.Button(
            ventana,
            text=nombre,
            width=30,
            bg="gray20",
            fg="white",
            command=lambda t=texto: alternar(t)
        )

        boton.pack(pady=5)


# ---------------- FUNCIONALIDAD PROGRAMADA ---------------- #

def simulador_pila():

    ventana = tk.Toplevel(root)
    ventana.title("Simulador de Pilas")
    ventana.geometry("450x500")
    ventana.configure(bg="black")

    pila=[]

    entrada=tk.Entry(ventana,font=("Arial",12))
    entrada.pack(pady=10)

    lista=tk.Listbox(ventana,width=25,height=12,font=("Arial",12))
    lista.pack()

    def actualizar():
        lista.delete(0,tk.END)
        for elemento in reversed(pila):
            lista.insert(tk.END,elemento)

    def insertar():
        dato=entrada.get()
        if dato!="":
            pila.append(dato)
            entrada.delete(0,tk.END)
            actualizar()

    def eliminar():
        if pila:
            pila.pop()
            actualizar()

    tk.Button(
        ventana,
        text="Push",
        command=insertar,
        bg="green",
        fg="white",
        width=15
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Pop",
        command=eliminar,
        bg="red",
        fg="white",
        width=15
    ).pack(pady=5)


# ---------------- PRINCIPAL ---------------- #

root=tk.Tk()
root.title("Proyecto Final")
root.geometry("900x600")
root.configure(bg="black")

titulo=tk.Label(
    root,
    text="SIMULADOR DE ESTRUCTURAS DE DATOS",
    font=("Arial",22,"bold"),
    bg="black",
    fg="white"
)

titulo.pack(pady=20)

barra=tk.Menu(root)

menu_inicio=tk.Menu(barra,tearoff=0)
menu_inicio.add_command(label="Inicio",command=ventana_inicio)

menu_estructuras=tk.Menu(barra,tearoff=0)
menu_estructuras.add_command(label="Información",command=ventana_estructuras)
menu_estructuras.add_separator()
menu_estructuras.add_command(label="Simulador de Pilas",command=simulador_pila)

menu_orden=tk.Menu(barra,tearoff=0)
menu_orden.add_command(label="Métodos",command=ventana_ordenamiento)

menu_busqueda=tk.Menu(barra,tearoff=0)
menu_busqueda.add_command(label="Métodos",command=ventana_busqueda)

barra.add_cascade(label="Inicio",menu=menu_inicio)
barra.add_cascade(label="Estructuras",menu=menu_estructuras)
barra.add_cascade(label="Métodos de Ordenamiento",menu=menu_orden)
barra.add_cascade(label="Métodos de Búsqueda",menu=menu_busqueda)

root.config(menu=barra)

root.mainloop()