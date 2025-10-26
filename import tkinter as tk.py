import tkinter as tk
from tkinter import ttk, messagebox
import math

# --- Función principal para método de Euler ---
def metodo_euler(funcion, solucion_real_str, x0, y0, h, n):
    lista_x = [x0]
    lista_y = [y0]
    resultados = []

    def f(x, y):
        return eval(funcion)

    
    for i in range(n):
        y_nuevo = y0 + h * f(x0, y0)
        x0 = round(x0 + h, 5)
        y0 = round(y_nuevo, 5)

        lista_x.append(x0)
        lista_y.append(y0)

    
    e = math.e  
    
    for i in range(len(lista_x)):
        x_val = lista_x[i]
        y_val = lista_y[i]
        x = x_val 
        #y = y_val
        try:
            yr = round(eval(solucion_real_str), 6)
        except Exception as e:
            messagebox.showerror( f"No se pudo evaluar la solución real con x = {x}.\nDetalle: {e}")
            return []
       
        
        #if solucion_real_entry.get() == "math.log(x)":
            #EBS = round( y_val - yr, 6)
            #EBS_PO = round(((y_val-yr) / yr) * 100, 2)
        #else:
        EBS = round(math.fabs(yr - y_val), 6)
        #EBS_PO= math.fabs(EBS)*100

        if yr == 0:
            EBS_PO = 0.0 
        else:
            #EBS_PO= math.fabs(EBS)*100
            EBS_PO = round((math.fabs((yr - y_val)) / yr) * 100, 2)
            
        resultados.append((x_val, y_val, yr, EBS, EBS_PO))

    return resultados


# --- Interfaz gráfica ---
def crear_entry_con_borde(master, texto_placeholder):
    entry = tk.Entry(master, width=30, bd=2, relief="solid", fg='grey')
    entry.insert(0, texto_placeholder)

    def desactivar_placeholder(event):
        if entry.get() == texto_placeholder:
            entry.delete(0, tk.END)
            entry.config(fg='black')

    def activar_placeholder(event):
        if not entry.get():
            entry.insert(0, texto_placeholder)
            entry.config(fg='grey')

    entry.bind('<FocusIn>', desactivar_placeholder)
    entry.bind('<FocusOut>', activar_placeholder)
    return entry

# --- Función para ejecutar ---
def ejecutar_metodo():
    try:
        funcion = ecuacion.get()
        solucion_real = solucion_real_entry.get() 
        
        x0_val = float(x0.get())
        y0_val = float(y0.get())
        h_val = float(h.get())
        n_val = int(iteracion.get())

       
        resultados = metodo_euler(funcion, solucion_real, x0_val, y0_val, h_val, n_val)

        # Limpia tabla
        for row in tabla.get_children():
            tabla.delete(row)

        #  nuevos resultados
        for fila in resultados:
            tabla.insert("", "end", values=fila)

    except Exception as e:
        messagebox.showerror("Error", f"Revisa tus entradas.\nDetalles: {e}")


# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Comprobador del Método de Euler")
ventana.geometry("600x600") 


ecuacion = crear_entry_con_borde(ventana, "Ecuación y' (ej: 1/x)")
ecuacion.grid(row=0, column=0, padx=20, pady=10, sticky="ew")


solucion_real_entry = crear_entry_con_borde(ventana, "Solución Real ")
solucion_real_entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew")


y0 = crear_entry_con_borde(ventana, "Y0")
y0.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

x0 = crear_entry_con_borde(ventana, "X0")
x0.grid(row=3, column=0, padx=20, pady=10, sticky="ew")

h = crear_entry_con_borde(ventana, "h")
h.grid(row=4, column=0, padx=20, pady=10, sticky="ew")

iteracion = crear_entry_con_borde(ventana, "Número de iteraciones (n)")
iteracion.grid(row=5, column=0, padx=20, pady=10, sticky="ew")

boton = tk.Button(ventana, text="Ejecutar Método de Euler", command=ejecutar_metodo, bd=2, relief="solid")
boton.grid(row=6, column=0, padx=20, pady=15)

# --- Tabla de resultados ---
columnas = ("x", "y (Euler)", "valor real", "error real", "EBS %")
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=10)

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=130, anchor="center")

tabla.grid(row=7, column=0, padx=20, pady=10)

ventana.grid_columnconfigure(0, weight=1)
ventana.mainloop()