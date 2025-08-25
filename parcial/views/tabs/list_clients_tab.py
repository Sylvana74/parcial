import tkinter as tk
from tkinter import ttk

class ListClientsTab:
    def __init__(self, parent, client_controller):
        self.controller = client_controller
        self.pagination = {
            "current_page": 1,
            "rows_per_page": 10,
            "total_count": 0,
        }

        self.frame = tk.Frame(parent)
        self._build_ui()

    def _build_ui(self):
        self.content_frame = tk.Frame(self.frame)
        self.content_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.table = ttk.Treeview(
            self.content_frame,
            columns=("ID", "Nombre", "Apellido", "Calle"),
            show="headings"
        )
        for col in ("ID", "Nombre", "Apellido", "Calle"):
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")

        self.table.pack(fill="both", expand=True)

        pagination_frame = tk.Frame(self.frame)
        pagination_frame.pack(pady=10)

        self.prev_button = tk.Button(pagination_frame, text="Anterior", command=self.previous_page)
        self.prev_button.grid(row=0, column=0, padx=5)

        self.page_label = tk.Label(pagination_frame, text="Página 1")
        self.page_label.grid(row=0, column=1, padx=5)

        self.next_button = tk.Button(pagination_frame, text="Siguiente", command=self.next_page)
        self.next_button.grid(row=0, column=2, padx=5)

        self.load_clients()

    def load_clients(self):
        clients, total_count = self.controller.get_all(
            page=self.pagination["current_page"],
            page_size=self.pagination["rows_per_page"]
        )
        self.pagination["total_count"] = total_count

        self.table.delete(*self.table.get_children())

        for client in clients:
            self.table.insert("", "end", values=(
                client.client_id, client.name, client.surname, client.street
            ))

        total_pages = max(1, (total_count + self.pagination["rows_per_page"] - 1) // self.pagination["rows_per_page"])
        self.page_label.config(text=f"Página {self.pagination['current_page']} de {total_pages}")

        self.prev_button.config(state="normal" if self.pagination["current_page"] > 1 else "disabled")
        self.next_button.config(state="normal" if self.pagination["current_page"] < total_pages else "disabled")

    def previous_page(self):
        if self.pagination["current_page"] > 1:
            self.pagination["current_page"] -= 1
            self.load_clients()

    def next_page(self):
        total_pages = max(1, (self.pagination["total_count"] + self.pagination["rows_per_page"] - 1) // self.pagination["rows_per_page"])
        if self.pagination["current_page"] < total_pages:
            self.pagination["current_page"] += 1
            self.load_clients()
