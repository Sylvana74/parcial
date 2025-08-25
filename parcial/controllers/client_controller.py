from data_mappers.client_data_mapper import ClientDataMapper
from models.client import Client

class ClientController:
    def __init__ (self, mapper=None):
        if mapper is None:
            raise ValueError("Se espera un objeto de ClientDataMapper")

        if not isinstance(mapper, ClientDataMapper):
            raise TypeError("Se espera una instancia de ClientDataMapper")

        else:
            self.mapper = mapper

    def create(self, client):
        if not isinstance(client, Client):
            raise TypeError("Se espera una instancia de Client")
        else:
            return self.mapper.create(client)

    def update(self, client):
        if not isinstance(client, Client):
            raise TypeError("Se espera una instancia de Client")
        else:
            return self.mapper.update(client)

    def delete(self, client_id):
        return self.mapper.delete(client_id)

    def get_by_id(self, client_id):
        return self.mapper.get_by_id(client_id)

    def get_all(self, page=1, page_size=10, order_by="client_id", order_direction="ASC"):
        return self.mapper.get_all(page, page_size, order_by, order_direction)
