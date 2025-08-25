import tkinter as tk

from controllers.client_controller import ClientController
from data_mappers.client_data_mapper import ClientDataMapper
from views.application import Application

if __name__ == "__main__":
    mapper = ClientDataMapper()
    client_controller = ClientController(mapper)

    root = tk.Tk()
    app = Application(root, client_controller)
    app.mainloop()