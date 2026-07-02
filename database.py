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
        SELECT id, funko_nummer, name, sticker
        FROM pops
        ORDER BY id DESC
    """)

    daten = cursor.fetchall()

    conn.close()

    return daten
def delete_pop(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM pops
        WHERE id = ?
    """, (pop_id,))

    conn.commit()
    conn.close()


def get_pop_by_id(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, funko_nummer, name, serie, sticker
        FROM pops
        WHERE id = ?
    """, (pop_id,))

    pop = cursor.fetchone()

    conn.close()

    return pop


def update_pop(pop_id, funko_nummer, name, serie):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pops
        SET funko_nummer = ?,
            name = ?,
            serie = ?
        WHERE id = ?
    """, (
        funko_nummer,
        name,
        serie,
        pop_id
    ))

    conn.commit()
    conn.close()
def set_favorit(pop_id, favorit):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pops
        SET favorit = ?
        WHERE id = ?
    """, (favorit, pop_id))

    conn.commit()
    conn.close()


def is_favorit(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT favorit
        FROM pops
        WHERE id = ?
    """, (pop_id,))

    daten = cursor.fetchone()

    conn.close()

    if daten:
        return daten[0]

    return 0
   