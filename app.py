import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from modelo import DatabaseManager
from PIL import Image, ImageTk


class InterfazConcesionario:
    def __init__(self, root, db: DatabaseManager):
        self.root = root
        self.db = db

        root.title("Concesionario IMPERIUM MOTORS")
        root.geometry("900x650")
        root.configure(bg="#1a1a1a")

        titulo = tk.Label(root, text="🏎️ Concesionario IMPERIUM MOTORS 🏎️", 
                          font=("Arial Black", 20), fg="gold", bg="#1a1a1a")
        titulo.pack(pady=10)

        # --- Tabla de ventas ---
        self.tree = ttk.Treeview(root, columns=("Cliente", "Documento", "Auto", "Precio", "Fecha"), show='headings')
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        self.tree.pack(fill="both", expand=True, pady=10)

        # --- Formulario para clientes ---
        frame_cliente = tk.LabelFrame(root, text="Registrar Cliente", fg="gold", bg="#1a1a1a", font=("Arial", 12, "bold"))
        frame_cliente.pack(fill="x", padx=20, pady=10)

        tk.Label(frame_cliente, text="Nombre:", fg="white", bg="#1a1a1a").grid(row=0, column=0)
        self.entry_nombre = tk.Entry(frame_cliente, width=25)
        self.entry_nombre.grid(row=0, column=1)

        tk.Label(frame_cliente, text="Documento:", fg="white", bg="#1a1a1a").grid(row=1, column=0)
        self.entry_documento = tk.Entry(frame_cliente, width=25)
        self.entry_documento.grid(row=1, column=1)

        tk.Label(frame_cliente, text="Teléfono:", fg="white", bg="#1a1a1a").grid(row=2, column=0)
        self.entry_telefono = tk.Entry(frame_cliente, width=25)
        self.entry_telefono.grid(row=2, column=1)

        self.combo_tipo = ttk.Combobox(frame_cliente, values=["Regular", "VIP"], state="readonly")
        self.combo_tipo.grid(row=3, column=1)
        self.combo_tipo.set("Regular")

        tk.Button(frame_cliente, text="➕ Registrar Cliente", bg="gold", command=self.registrar_cliente).grid(row=4, column=0, columnspan=2, pady=5)

        # --- Formulario para ventas ---
        frame_ventas = tk.LabelFrame(root, text="Registrar Venta", fg="gold", bg="#1a1a1a", font=("Arial", 12, "bold"))
        frame_ventas.pack(fill="x", padx=20, pady=10)

        tk.Label(frame_ventas, text="Cliente:", fg="white", bg="#1a1a1a").grid(row=0, column=0)
        self.combo_clientes = ttk.Combobox(frame_ventas, state="readonly", width=40)
        self.combo_clientes.grid(row=0, column=1)

        tk.Label(frame_ventas, text="Auto:", fg="white", bg="#1a1a1a").grid(row=1, column=0)
        self.combo_autos = ttk.Combobox(frame_ventas, state="readonly", width=40)
        self.combo_autos.grid(row=1, column=1)

        tk.Button(frame_ventas, text="💰 Registrar Venta", bg="gold", command=self.registrar_venta).grid(row=2, column=0, columnspan=2, pady=5)

        # --- Botón de reset ---
        tk.Button(root, text="🗑️ Borrar Memoria", bg="red", fg="white", command=self.resetear).pack(pady=10)

        self.actualizar_combobox()
        self.cargar_datos()

    def registrar_cliente(self):
        nombre = self.entry_nombre.get()
        documento = self.entry_documento.get()
        telefono = self.entry_telefono.get()
        tipo = self.combo_tipo.get()

        if not nombre or not documento or not telefono:
            messagebox.showwarning("Campos incompletos", "Debes llenar todos los campos.")
            return

        self.db.insert_cliente(nombre, documento, telefono, tipo)
        self.actualizar_combobox()
        messagebox.showinfo("Éxito", "Cliente registrado exitosamente.")

    def registrar_venta(self):
        cliente_text = self.combo_clientes.get()
        auto_text = self.combo_autos.get()

        if not cliente_text or not auto_text:
            messagebox.showwarning("Campos incompletos", "Debes seleccionar cliente y auto.")
            return

        cliente_id = int(cliente_text.split(" - ")[0])
        auto_id = int(auto_text.split(" - ")[0])
        precio = float(auto_text.split("$")[-1].replace(",", "").strip())

        self.db.registrar_venta(cliente_id, auto_id, datetime.now().strftime("%Y-%m-%d %H:%M"), precio)
        self.actualizar_combobox()
        self.cargar_datos()
        messagebox.showinfo("Éxito", "Venta registrada correctamente.")

    def actualizar_combobox(self):
        self.combo_clientes['values'] = [f"{c[0]} - {c[1]}" for c in self.db.get_clientes()]
        self.combo_autos['values'] = [f"{a[0]} - {a[1]} {a[2]} ({a[3]})  ${a[4]:,.0f}" for a in self.db.get_autos_disponibles()]

    def cargar_datos(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for venta in self.db.get_ventas():
            self.tree.insert("", "end", values=venta)

    def resetear(self):
        self.db.reset_db()
        messagebox.showinfo("Memoria Borrada", "La base de datos ha sido reiniciada.\nReinicia el programa.")
        self.root.destroy()

if __name__ == "__main__":
    db = DatabaseManager()

    if not db.get_autos_disponibles():
        db.insert_auto("Ferrari", "F8 Tributo", 2022, 320000000)
        db.insert_auto("Ferrari", "SF90 Stradale", 2023, 450000000)
        db.insert_auto("Ferrari", "Roma", 2023, 380000000)

        db.insert_auto("Lamborghini", "Huracán EVO", 2023, 350000000)
        db.insert_auto("Lamborghini", "Aventador SVJ", 2022, 500000000)
        db.insert_auto("Lamborghini", "Urus", 2023, 420000000)

        db.insert_auto("Porsche", "911 Turbo S", 2023, 290000000)
        db.insert_auto("Porsche", "Taycan Turbo S", 2023, 270000000)
        db.insert_auto("Porsche", "Cayenne Turbo GT", 2022, 250000000)

        db.insert_auto("McLaren", "720S", 2022, 360000000)
        db.insert_auto("McLaren", "Artura", 2023, 340000000)
        db.insert_auto("McLaren", "Senna", 2022, 600000000)

        db.insert_auto("Bugatti", "Chiron Super Sport", 2023, 1200000000)
        db.insert_auto("Bugatti", "Divo", 2022, 1100000000)

        db.insert_auto("Aston Martin", "DB11", 2023, 300000000)
        db.insert_auto("Aston Martin", "Valkyrie", 2023, 950000000)
        db.insert_auto("Aston Martin", "Vantage", 2022, 270000000)

        db.insert_auto("Rolls-Royce", "Phantom", 2023, 800000000)
        db.insert_auto("Rolls-Royce", "Cullinan", 2022, 750000000)
        db.insert_auto("Rolls-Royce", "Ghost", 2023, 720000000)

        db.insert_auto("Bentley", "Continental GT", 2023, 400000000)
        db.insert_auto("Bentley", "Flying Spur", 2022, 380000000)
        db.insert_auto("Bentley", "Bentayga", 2023, 420000000)

        db.insert_auto("Maserati", "MC20", 2023, 310000000)
        db.insert_auto("Maserati", "Levante Trofeo", 2022, 270000000)
        db.insert_auto("Maserati", "Quattroporte", 2023, 260000000)

        db.insert_auto("Mercedes-Benz", "AMG GT Black Series", 2022, 450000000)
        db.insert_auto("Mercedes-Benz", "S-Class Maybach", 2023, 500000000)
        db.insert_auto("Mercedes-Benz", "G-Class AMG G63", 2022, 350000000)

        db.insert_auto("BMW", "M8 Competition", 2022, 280000000)
        db.insert_auto("BMW", "i8 Roadster", 2020, 240000000)
        db.insert_auto("BMW", "XM", 2023, 300000000)

        db.insert_auto("Audi", "R8 V10 Plus", 2022, 290000000)
        db.insert_auto("Audi", "RS e-tron GT", 2023, 270000000)
        db.insert_auto("Audi", "Q8 RS", 2022, 250000000)

        db.insert_auto("Koenigsegg", "Jesko", 2023, 1300000000)
        db.insert_auto("Koenigsegg", "Regera", 2022, 1100000000)

        db.insert_auto("Pagani", "Huayra Roadster", 2022, 1200000000)
        db.insert_auto("Pagani", "Zonda HP Barchetta", 2019, 1400000000)

    root = tk.Tk()
    app = InterfazConcesionario(root, db)
    root.mainloop()
