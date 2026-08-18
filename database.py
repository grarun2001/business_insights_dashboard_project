import sqlite3

DATABASE_NAME = "northwind.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    return connection


def check_tables():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        ORDER BY name;
    """)

    tables = cursor.fetchall()

    print("\nTables available in database:")
    for table in tables:
        print("-", table[0])

    connection.close()