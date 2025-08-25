class Client:
    def __init__(self, id=None, name=None, surname=None, street=None, client_id=None):
        self.id = id
        self.name = name
        self.surname = surname
        self.street = street
        self.client_id = client_id

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "street": self.street,
            "client_id": self.client_id
        }