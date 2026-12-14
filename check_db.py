from database.database import get_connection

connection = get_connection()

try:
    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print("Database tables:")

    for table in tables:
        print(table["name"])

finally:
    connection.close()
