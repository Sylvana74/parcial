import tkinter as tk
from tkinter import messagebox

class EditClientTab:
    def __init__(self, parent, client_controller, on_client_updated):
        self.controller = client_controller
        self.on_client_updated = on_client_updated
        self.client = None
        self.frame = tk.Frame(parent)
        self._build_ui()

    def _build_ui(self):
        search_frame = tk.Frame(self.frame)
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Buscar cliente por ID:").pack(side="left")
        self.search_var = tk.StringVar()
        tk.Entry(search_frame, textvariable=self.search_var, width=20).pack(side="left", padx=5)

        tk.Button(search_frame, text="Buscar", command=self.search_client).pack(side="left")

        self.form_frame = tk.Frame(self.frame)
        self.form_frame.pack(pady=10)

        tk.Label(self.form_frame, text="ID:").grid(row=0, column=0, sticky="w")
        self.id_var = tk.StringVar()
        self.id_entry = tk.Entry(self.form_frame, textvariable=self.id_var, state="readonly")
        self.id_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="Nombre:").grid(row=1, column=0, sticky="w")
        self.name_var = tk.StringVar()
        self.name_entry = tk.Entry(self.form_frame, textvariable=self.name_var, width=30)
        self.name_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="Apellido:").grid(row=2, column=0, sticky="w")
        self.surname_var = tk.StringVar()
        self.surname_entry = tk.Entry(self.form_frame, textvariable=self.surname_var, width=30)
        self.surname_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="Calle:").grid(row=3, column=0, sticky="w")
        self.street_var = tk.StringVar()
        self.street_entry = tk.Entry(self.form_frame, textvariable=self.street_var, width=30)
        self.street_entry.grid(row=3, column=1, padx=5, pady=5)

        self.save_button = tk.Button(self.frame, text="Guardar Cambios", command=self.update_client, state="disabled")
        self.save_button.pack(pady=10)

    def search_client(self):
        client_id = self.search_var.get().strip()
        if not client_id.isdigit():
            messagebox.showerror("Error", "Debe ingresar un ID válido")
            return

        client = self.controller.get_by_id(int(client_id))
        if client:
            self.client = client
            self.id_var.set(client.client_id)
            self.name_var.set(client.name)
            self.surname_var.set(client.surname)
            self.street_var.set(client.street)
            self.save_button.config(state="normal")
        else:
            messagebox.showinfo("No encontrado", f"No se encontró cliente con ID {client_id}")
            self.clear_form()

    def update_client(self):
        if not self.client:
            return

        self.client.name = self.name_var.get().strip()
        self.client.surname = self.surname_var.get().strip()
        self.client.street = self.street_var.get().strip()

        updated = self.controller.update(self.client)
        if updated:
            messagebox.showinfo("Éxito", "Cliente actualizado correctamente")
            self.on_client_updated()
        else:
            messagebox.showerror("Error", "No se pudo actualizar el cliente")

    def clear_form(self):
        self.client = None
        self.id_var.set("")
        self.name_var.set("")
        self.surname_var.set("")
        self.street_var.set("")
        self.save_button.config(state="disabled")
