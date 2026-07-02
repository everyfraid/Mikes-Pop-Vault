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
            notizen TEXT,
            bild TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_pop(funko_nummer, name, serie):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pops (
            funko_nummer,
            name,
            serie
        )
        VALUES (?, ?, ?)
    """, (
        funko_nummer,
        name,
        serie
    ))

    conn.commit()
    conn.close()


def get_all_pops():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            funko_nummer,
            name,
            serie,
            sticker,
            favorit,
            bild
        FROM pops
        ORDER BY id DESC
    """)

    daten = cursor.fetchall()

    conn.close()

    return daten


def get_pop_by_id(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            funko_nummer,
            name,
            serie,
            sticker,
            favorit,
            bild
        FROM pops
        WHERE id = ?
    """, (pop_id,))

    daten = cursor.fetchone()

    conn.close()

    return daten


def update_pop(pop_id, funko_nummer, name, serie):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pops
        SET
            funko_nummer = ?,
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


def delete_pop(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM pops
        WHERE id = ?
    """, (pop_id,))

    conn.commit()
    conn.close()


def set_favorit(pop_id, favorit):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pops
        SET favorit = ?
        WHERE id = ?
    """, (
        favorit,
        pop_id
    ))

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
        return bool(daten[0])

    return False


def set_bild(pop_id, dateiname):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pops
        SET bild = ?
        WHERE id = ?
    """, (
        dateiname,
        pop_id
    ))

    conn.commit()
    conn.close()


def update_database():

    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            ALTER TABLE pops
            ADD COLUMN bild TEXT
        """)
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()

def get_bild(pop_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT bild
        FROM pops
        WHERE id = ?
    """, (pop_id,))

    daten = cursor.fetchone()

    conn.close()

    if daten:
        return daten[0]

    return None