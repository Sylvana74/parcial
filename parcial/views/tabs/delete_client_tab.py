import tkinter as tk
from tkinter import ttk, messagebox

class DeleteClientTab:
    def __init__(self, parent, client_controller, on_client_deleted):
        self.controller = client_controller
        self.on_client_deleted = on_client_deleted
        self.frame = tk.Frame(parent)
        self._build_ui()

    def _build_ui(self):
        search_frame = tk.Frame(self.frame)
        search_frame.pack(pady=10)

        tk.Label(search_frame, text="Buscar por ID o nombre:").pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", padx=5)

        search_button = tk.Button(search_frame, text="Buscar", command=self.search_clients)
        search_button.pack(side="left")

        # Tabla
        self.table = ttk.Treeview(self.frame, columns=("ID", "Nombre", "Apellido", "Calle"), show="headings")
        for col in ("ID", "Nombre", "Apellido", "Calle"):
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")

        self.table.pack(fill="both", expand=True, padx=10, pady=10)

        delete_button = tk.Button(self.frame, text="Eliminar seleccionado", command=self.delete_selected)
        delete_button.pack(pady=5)

    def search_clients(self):
        query = self.search_var.get().strip().lower()
        if not query:
            messagebox.showinfo("Error", "Debe ingresar un ID, nombre o apellido para buscar")
            return

        all_clients, _ = self.controller.get_all(page=1, page_size=999)

        if query.isdigit():
            filtered = [c for c in all_clients if str(c.client_id) == query]
        else:
            filtered = [
                c for c in all_clients
                if query in c.name.lower() or query in c.surname.lower()
            ]

        self.table.delete(*self.table.get_children())
        for client in filtered:
            self.table.insert("", "end", values=(client.client_id, client.name, client.surname, client.street))

    def delete_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("Atención", "Debe seleccionar un cliente para eliminar")
            return

        client_data = self.table.item(selected[0])["values"]
        client_id = client_data[0]

        confirm = messagebox.askyesno("Confirmar eliminación", f"¿Está seguro que desea eliminar al cliente con ID {client_id}?")
        if confirm:
            success = self.controller.delete(client_id)
            if success:
                messagebox.showinfo("Éxito", f"Cliente con ID {client_id} eliminado correctamente")
                self.table.delete(selected[0])
                self.on_client_deleted()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el cliente")


  