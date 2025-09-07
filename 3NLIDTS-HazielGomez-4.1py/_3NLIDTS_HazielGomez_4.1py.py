import tkinter as tk
from tkinter import messagebox

# -------------------- Funciones --------------------
def limpiar_campos():
    """Limpia todos los campos del formulario y reinicia el género."""
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def guardar_valores():
    """Guarda los datos en un archivo y muestra un mensaje de confirmación."""
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    # Validación básica
    if not (nombres and apellidos and edad and estatura and telefono):
        messagebox.showwarning("Campos incompletos", "Por favor, complete todos los campos.")
        return

    try:
        edad_num = int(edad)
        if edad_num <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Ingrese una edad válida (número mayor que 0).")
        return

    try:
        estatura_num = float(estatura)
        if estatura_num <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Ingrese una estatura válida (número mayor que 0).")
        return

    genero = "Hombre" if var_genero.get() == 1 else "Mujer" if var_genero.get() == 2 else "No especificado"

    # Armar datos
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad_num} años\n"
        f"Estatura: {estatura_num} m\n"
        f"Teléfono: {telefono}\n"
        f"Género: {genero}"
    )

    # Guardar en archivo
    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Datos guardados", f"Datos guardados con éxito:\n\n{datos}")
    limpiar_campos()

# -------------------- Ventana principal --------------------
ventana = tk.Tk()
ventana.geometry("520x580")
ventana.title("Formulario V0.02")  # Versión actualizada

# Variable para los RadioButtons
var_genero = tk.IntVar(value=0)

# -------------------- Creación de widgets --------------------
campos = [
    ("Nombre:", "tbNombre"),
    ("Apellidos:", "tbApellidos"),
    ("Teléfono:", "tbTelefono"),
    ("Edad:", "tbEdad"),
    ("Estatura:", "tbEstatura")
]

# Crear Labels y Entrys dinámicamente
for label_text, var_name in campos:
    lbl = tk.Label(ventana, text=label_text)
    lbl.pack(pady=(10,0))
    entry = tk.Entry(ventana)
    entry.pack(pady=(0,5))
    globals()[var_name] = entry  # Crea variables globales dinámicamente

# Género
lblGenero = tk.Label(ventana, text="Género")
lblGenero.pack(pady=(10,0))
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbMujer.pack()

# Botones
btnBorrar = tk.Button(ventana, text="Borrar valores", command=limpiar_campos)
btnBorrar.pack(pady=(20,5))

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores)
btnGuardar.pack(pady=(0,10))

# -------------------- Ejecutar ventana --------------------
ventana.mainloop()
