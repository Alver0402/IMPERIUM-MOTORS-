import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_name="concesionario.db"):
        self.db_name = db_name
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            documento TEXT NOT NULL,
            telefono TEXT NOT NULL,
            tipo TEXT DEFAULT "Regular"
        )
        ''')

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS autos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            anio INTEGER NOT NULL,
            precio REAL NOT NULL,
            disponible INTEGER DEFAULT 1
        )
        ''')

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            auto_id INTEGER,
            fecha TEXT,
            total REAL,
            FOREIGN KEY(cliente_id) REFERENCES clientes(id),
            FOREIGN KEY(auto_id) REFERENCES autos(id)
        )
        ''')

        self.conn.commit()

    def insert_cliente(self, nombre, documento, telefono, tipo="Regular"):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO clientes (nombre, documento, telefono, tipo) VALUES (?, ?, ?, ?)",
                       (nombre, documento, telefono, tipo))
        self.conn.commit()

    def insert_auto(self, marca, modelo, anio, precio):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO autos (marca, modelo, anio, precio) VALUES (?, ?, ?, ?)",
                       (marca, modelo, anio, precio))
        self.conn.commit()

    def get_clientes(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM clientes")
        return cursor.fetchall()

    def get_autos_disponibles(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM autos WHERE disponible=1")
        return cursor.fetchall()

    def registrar_venta(self, cliente_id, auto_id, fecha, total):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO ventas (cliente_id, auto_id, fecha, total) VALUES (?, ?, ?, ?)",
                       (cliente_id, auto_id, fecha, total))
        cursor.execute("UPDATE autos SET disponible=0 WHERE id=?", (auto_id,))
        self.conn.commit()

    def get_ventas(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT v.id, c.nombre, c.documento, a.marca || ' ' || a.modelo, v.total, v.fecha
            FROM ventas v
            JOIN clientes c ON v.cliente_id = c.id
            JOIN autos a ON v.auto_id = a.id
        ''')
        return cursor.fetchall()

    def reset_db(self):
        """Borra toda la base de datos"""
        self.conn.close()
        if os.path.exists(self.db_name):
            os.remove(self.db_name)
