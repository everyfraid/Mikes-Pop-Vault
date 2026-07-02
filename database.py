import sqlite3

DB_NAME = "data/pops.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_database():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            funko_nummer TEXT,
            name TEXT,
            serie TEXT,
            sticker TEXT,
            variante TEXT,
            zustand TEXT,
            favorit INTEGER DEFAULT 0,
            kaufpreis REAL,
            kaufdatum TEXT,
            standort TEXT,
            notizen TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_pop(funko_nummer, name, serie):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pops (funko_nummer, name, serie)
        VALUES (?, ?, ?)
    """, (funko_nummer, name, serie))

    conn.commit()
    conn.close()
    
def get_all_pops():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT funko_nummer, name, sticker
        FROM pops
        ORDER BY id DESC
    """)

    daten = cursor.fetchall()

    conn.close()

    return daten