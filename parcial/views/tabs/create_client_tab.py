import tkinter as tk
from tkinter import messagebox
from models.client import Client

class CreateClientTab:
    def __init__(self, parent, client_controller, on_client_created=None):
        self.controller = client_controller
        self.on_client_created = on_client_created or (lambda: None)

        self.frame = tk.Frame(parent)
        self.name = tk.StringVar()
        self.surname = tk.StringVar()
        self.street = tk.StringVar()

        self._build_form()

    def _build_form(self):
        label = tk.Label(self.frame, text="Crear Cliente")
        label.pack(pady=10)

        form_frame = tk.Frame(self.frame)
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Nombre").grid(row=0, column=0, sticky="w")
        name_entry = tk.Entry(form_frame, textvariable=self.name, width=30)
        name_entry.grid(row=1, column=0, padx=5, pady=(0, 10))

        tk.Label(form_frame, text="Apellido").grid(row=2, column=0, sticky="w")
        surname_entry = tk.Entry(form_frame, textvariable=self.surname, width=30)
        surname_entry.grid(row=3, column=0, padx=5, pady=(0, 10))

        tk.Label(form_frame, text="Calle").grid(row=4, column=0, sticky="w")
        street_entry = tk.Entry(form_frame, textvariable=self.street, width=30)
        street_entry.grid(row=5, column=0, padx=5, pady=(0, 10))

        self.create_button = tk.Button(form_frame, text="Crear", command=self.create_client, state="disabled")
        self.create_button.grid(row=6, column=0, sticky="we", pady=5)

        for entry in (name_entry, surname_entry, street_entry):
            entry.bind("<KeyRelease>", self.check_form)

    def check_form(self, _):
        if self.name.get() and self.surname.get() and self.street.get():
            self.create_button.config(state="normal")
        else:
            self.create_button.config(state="disabled")

    def create_client(self):
        client = self.controller.create(Client(
            name=self.name.get(),
            surname=self.surname.get(),
            street=self.street.get()
        ))

        if client:
            messagebox.showinfo("Cliente creado", f"ID: {client.client_id}\nNombre: {client.name}")
            self.name.set("")
            self.surname.set("")
            self.street.set("")
            self.create_button.config(state="disabled")
            self.on_client_created()
        else:
            messagebox.showerror("Error", "No se pudo crear el cliente")
