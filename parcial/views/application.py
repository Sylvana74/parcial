import tkinter as tk
from tkinter import ttk

from views.tabs.create_client_tab import CreateClientTab
from views.tabs.delete_client_tab import DeleteClientTab
from views.tabs.list_clients_tab import ListClientsTab
from views.tabs.edit_client_tab import EditClientTab

class Application(tk.Frame):
    client_controller = None

    create_tab = None
    list_tab = None
    delete_tab = None
    update_tab = None

    def __init__(self, master, client_controller):
        super().__init__(master)

        self.client_controller = client_controller
        
        master.geometry("800x600")
        master.title("Parcial Algoritmos II - NicBread - Clientes")
        master.columnconfigure(0, weight=1)
        master.rowconfigure(0, weight=1)
        self.grid(sticky="nsew")

        self._create_tabs(master)

    def _create_tabs(self, master):
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True)

        self.create_tab = CreateClientTab(
            self, 
            self.client_controller, 
            on_client_created=self._refresh_list_tab
        )
        notebook.add(self.create_tab.frame, text="Crear Cliente")

        self.delete_tab = DeleteClientTab(
            self, 
            self.client_controller, 
            on_client_deleted=self._refresh_list_tab
        )
        notebook.add(self.delete_tab.frame, text="Eliminar Cliente")

        self.list_tab = ListClientsTab(
            self, 
            self.client_controller
        )
        notebook.add(self.list_tab.frame, text="Listar Clientes")

        self.edit_tab = EditClientTab(
            self, 
            self.client_controller, 
            on_client_updated=self._refresh_list_tab
        )
        notebook.add(self.edit_tab.frame, text="Editar Cliente")

    def _refresh_list_tab(self):
        if self.list_tab is not None:
            self.list_tab.load_clients()