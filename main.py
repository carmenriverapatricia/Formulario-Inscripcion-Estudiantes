import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.title("Formulario de Inscripción de Estudiantes")
ventana.geometry("650x700")
ventana.resizable(False, False)

titulo = tk.Label(ventana, text="FORMULARIO DE INSCRIPCIÓN", font=("Arial", 18, "bold"), fg="#243B64")
titulo.grid(row=0, column=0, columnspan=3, pady=20)

tk.Label(ventana, text="Nombre:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
entrada_nombre = tk.Entry(ventana, width=35)
entrada_nombre.grid(row=1, column=1, padx=10, pady=8, sticky="w")

tk.Label(ventana, text="Apellido:").grid(row=2, column=0, padx=10, pady=8, sticky="e")
entrada_apellido = tk.Entry(ventana, width=35)
entrada_apellido.grid(row=2, column=1, padx=10, pady=8, sticky="w")

tk.Label(ventana, text="Matrícula:").grid(row=3, column=0, padx=10, pady=8, sticky="e")
entrada_matricula = tk.Entry(ventana, width=35)
entrada_matricula.grid(row=3, column=1, padx=10, pady=8, sticky="w")

tk.Label(ventana, text="Edad:").grid(row=4, column=0, padx=10, pady=8, sticky="e")
entrada_edad = tk.Entry(ventana, width=35)
entrada_edad.grid(row=4, column=1, padx=10, pady=8, sticky="w")

tk.Label(ventana, text="Carrera:").grid(row=5, column=0, padx=10, pady=8, sticky="e")
carrera = ttk.Combobox(ventana, values=["Ingeniería de Software", "Contabilidad", "Derecho", "Administración"], state="readonly", width=32)
carrera.grid(row=5, column=1, padx=10, pady=8, sticky="w")

tk.Label(ventana, text="Turno:").grid(row=6, column=0, padx=10, pady=8, sticky="e")
turno = tk.StringVar(value="")

tk.Radiobutton(ventana, text="Matutino", variable=turno, value="Matutino").grid(row=6, column=1, sticky="w")
tk.Radiobutton(ventana, text="Vespertino", variable=turno, value="Vespertino").grid(row=7, column=1, sticky="w")
tk.Radiobutton(ventana, text="Nocturno", variable=turno, value="Nocturno").grid(row=8, column=1, sticky="w")

tk.Label(ventana, text="Cursos de interés:").grid(row=9, column=0, padx=10, pady=8, sticky="ne")

python_var = tk.BooleanVar()
excel_var = tk.BooleanVar()
ingles_var = tk.BooleanVar()

tk.Checkbutton(ventana, text="Python", variable=python_var).grid(row=9, column=1, sticky="w")
tk.Checkbutton(ventana, text="Excel", variable=excel_var).grid(row=10, column=1, sticky="w")
tk.Checkbutton(ventana, text="Inglés", variable=ingles_var).grid(row=11, column=1, sticky="w")

tk.Label(ventana, text="Asignaturas:").grid(row=12, column=0, padx=10, pady=8, sticky="ne")

lista_asignaturas = tk.Listbox(ventana, height=4, width=30, selectmode=tk.MULTIPLE)
lista_asignaturas.grid(row=12, column=1, padx=10, pady=8, sticky="w")

for asignatura in ["Programación", "Matemáticas", "Base de Datos", "Inglés", "Estadística"]:
    lista_asignaturas.insert(tk.END, asignatura)


def registrar():
    nombre = entrada_nombre.get().strip()
    apellido = entrada_apellido.get().strip()
    matricula = entrada_matricula.get().strip()
    edad = entrada_edad.get().strip()

    if not nombre or not apellido or not matricula or not edad:
        messagebox.showwarning("Campos incompletos", "Completa todos los datos personales.")
        return

    if not edad.isdigit() or int(edad) <= 0:
        messagebox.showerror("Edad inválida", "Introduce una edad válida.")
        return

    if not carrera.get() or not turno.get() or not lista_asignaturas.curselection():
        messagebox.showwarning("Selección incompleta", "Selecciona carrera, turno y al menos una asignatura.")
        return

    cursos = []

    if python_var.get():
        cursos.append("Python")
    if excel_var.get():
        cursos.append("Excel")
    if ingles_var.get():
        cursos.append("Inglés")

    asignaturas = [lista_asignaturas.get(i) for i in lista_asignaturas.curselection()]

    mensaje = (
        f"Estudiante: {nombre} {apellido}\n"
        f"Matrícula: {matricula}\n"
        f"Edad: {edad}\n"
        f"Carrera: {carrera.get()}\n"
        f"Turno: {turno.get()}\n"
        f"Cursos: {', '.join(cursos) if cursos else 'Ninguno'}\n"
        f"Asignaturas: {', '.join(asignaturas)}"
    )

    messagebox.showinfo("Inscripción exitosa", mensaje)


def limpiar():
    entrada_nombre.delete(0, tk.END)
    entrada_apellido.delete(0, tk.END)
    entrada_matricula.delete(0, tk.END)
    entrada_edad.delete(0, tk.END)
    carrera.set("")
    turno.set("")
    python_var.set(False)
    excel_var.set(False)
    ingles_var.set(False)
    lista_asignaturas.selection_clear(0, tk.END)


tk.Button(ventana, text="REGISTRAR", command=registrar, bg="#243B64", fg="white", width=15).grid(row=13, column=1, pady=15, sticky="w")

tk.Button(ventana, text="LIMPIAR", command=limpiar, width=15).grid(row=13, column=1, pady=15, sticky="e")

ventana.mainloop()