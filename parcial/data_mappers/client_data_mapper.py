import sqlite3
from models.client import Client

class ClientDataMapper:
    def __init__(self, db_name="clients.db"):
        self.db_name = db_name
        self.conn = None
        self._ensure_table_exists()

    def _get_connection(self):
        if self.conn is None:
            self.conn = sqlite3.connect(self.db_name)
            self.conn.row_factory = sqlite3.Row
        return self.conn

    def _ensure_table_exists(self):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS clients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        client_id INTEGER NOT NULL UNIQUE,
        name TEXT NOT NULL,
        surname TEXT NOT NULL,
        street TEXT NOT NULL
        )
        """)
        conn.commit()
        print(f"Tabla 'clients' creada en '{self.db_name}'")

    def create(self, client):
        if not isinstance(client, Client):
            raise TypeError("Se espera una instancia de: 'Client' ")
        if client.id is not None:
            raise ValueError("No se puede insertar un Cliente con un ID preexistente. Use update().")

        conn = self._get_connection()
        cursor = conn.cursor()
        try:

            result = cursor.execute("SELECT MAX(client_id) FROM clients").fetchone()[0]

            if result is None:
                client.client_id = 100 + 1
            else:
                client.client_id = int(result) + 1

            cursor.execute(
                "INSERT INTO clients(name, surname, client_id, street) VALUES (?,?,?,?)",
                (client.name, client.surname, client.client_id , client.street)
            )

        except sqlite3.Error as error:
            print(f"""
            Hubo un error creando el cliente: {client.name}, {client.surname}. 
            Error: {error}
            """ )
            conn.rollback()
            return None

        client.id = cursor.lastrowid
        conn.commit()
        print(f"Se creo el cliente {client.name}, {client.surname}, con el ID: {client.client_id}")
        return client

    def update(self, client):
        if not isinstance(client, Client):
            raise TypeError("Se espera una instancia de: 'Client' ")
        if client.id is None:
            raise ValueError("No se puede actualizar un Cliente no existente. Use create().")

        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE clients SET name = ?, surname = ?, street = ? WHERE client_id= ?",
                (client.name, client.surname, client.street, client.client_id)
            )
        except sqlite3.Error as error:
            print(f"""
            Hubo un error actualizando el cliente:{client.id} {client.name}, {client.surname}, {client.street}. 
            Error: {error}
        """)
            conn.rollback()
            return None
        conn.commit()

        if cursor.rowcount > 0:
            print(f"Se actualizo el cliente {client.name}, {client.surname}, {client.street}, con el ID: {client.id}")
            return client
        else:
            print(f"No se encontro el cliente con el id: {client.id}")
            return None

    def delete(self, client_id):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM clients WHERE client_id = ?", (client_id,))
        conn.commit()
        if cursor.rowcount > 0:
            print(f"Cliente con ID: {client_id} eliminado.")
            return True
        else:
            print(f"No se encontró el cliente con ID: {client_id} para eliminar.")
            return False

    def get_by_id(self, client_id):
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clients WHERE client_id = ?", (client_id,))
        row = cursor.fetchone()
        if row:
            return Client(id= row['id'], name=row['name'], surname=row['surname'], street=row['street'], client_id=row['client_id'])
        return None

    def get_all(self, page=1, page_size=10, order_by="client_id", order_direction="ASC"):
        conn = self._get_connection()
        cursor = conn.cursor()

        total_count = cursor.execute("SELECT COUNT(*) FROM clients").fetchone()[0]

        query = f"""
            SELECT * FROM clients 
            ORDER BY {order_by} {order_direction} 
            LIMIT {page_size} OFFSET {(page - 1) * page_size}
        """

        rows = cursor.execute(query).fetchall()

        clients = [
            Client(
                id=row["id"],
                name=row["name"],
                surname=row["surname"],
                street=row["street"],
                client_id=row["client_id"]
            )
            for row in rows
        ]

        return clients, total_count

