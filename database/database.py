import sqlite3

FILENAME = "data/online_shop.db"


"""CREATE TABLE"""


def create_table(table_name, values):
    columns = ", ".join(f"{key} {value}" for key, value in values.items())

    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()

        cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({columns});")

        connection.commit()
        return "Succes, Created table."


"""INSERT TABLE"""


# INSERT INTO ids (keys, value) VALUES (8, 12345678)
def insert_table(table_name, values):
    key_ = ", ".join(values.keys())
    placeholders = ", ".join("?" for _ in values)
    data = tuple(values.values())

    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute(
            f"INSERT INTO {table_name} ({key_}) VALUES ({placeholders});",
            data,
        )
        connection.commit()
        return "Succes, Inserted table."


"""UPDATE TABLE"""


# UPDATE ids SET keys = '', value= '' WHERE id = 1;
def update_table(table_name, update_values, id):
    columns = ", ".join(f"{key} = ?" for key in update_values)

    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute(
            f"UPDATE {table_name} SET {columns} WHERE id = ?;",
            (*update_values.values(), id),
        )
        connection.commit()
        return "Succes, Updated table."


"""DELETE TABLE"""


# DELETE FROM ids WHERE id = 1
def delete_table(table_name, id):
    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute(f"""DELETE FROM {table_name} WHERE id = ?""", (id,))
        connection.commit()
        return "Succes, Deleted table."


"""SELECT TABLE"""


# SELECT * FROM ids
def select_table(table_name):
    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute(f"""SELECT * FROM {table_name};""")
        rows = cursor.fetchall()
        return rows

        # if not rows:
        #     print("No data found.")
        #     return

        # print(f"===== {table_name.upper()} Table =====\n")
        # for row in rows:
        #     print(row)
