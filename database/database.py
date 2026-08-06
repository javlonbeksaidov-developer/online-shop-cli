import sqlite3

FILENAME = "data/online_shop.db"


"""CREATE TABLE"""


def create_table(table_name, values):
    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute("""CREATE TABLE ? (?);""", (table_name, values))


"""INSERT TABLE"""


def insert_table():
    pass


"""UPDATE TABLE"""


def update_table():
    pass


"""DELETE TABLE"""


def delete_table():
    pass


"""SELECT TABLE"""


# SELECT * FROM table_name
def select_table(table_name):
    with sqlite3.connect(FILENAME) as connection:
        cursor = connection.cursor()
        cursor.execute("""SELECT * FROM ?;""", (table_name,))
        rows = cursor.fetchall()

        print(f"===== {table_name.upper()} Table =====")
        if table_name == "ids":
            for index, row in enumerate(rows, start=1):
                print(f"{index}. ID: {row[0]} | Key: {row[1]} | Value: {row[2]} |")

        elif table_name == "cart":
            for index, row in enumerate(rows, start=1):
                print(
                    f"{index}. ID: {row[0]} | Card ID: {row[1]} | User ID: {row[2]} | Product ID: {row[3]} | quantity: {row[4]} | price: {row[5]} | stock_quantity: {row[6]} | added_at: {row[7]} |"
                )

        elif table_name == "category":
            for index, row in enumerate(rows, start=1):
                print(
                    f"{index}. ID: {row[0]} | Category ID: {row[1]} | Name: {row[2]} | Description: {row[3]} |"
                )

        elif table_name == "orders":
            for index, row in enumerate(rows, start=1):
                print(
                    f"{index}. ID: {row[0]} | Order ID: {row[1]} | User ID: {row[2]} | total_amount: {row[3]} | Shipping_address: {row[4]} | status: {row[5]} | Created_at: {row[7]} |"
                )

        elif table_name == "products":
            for index, row in enumerate(rows, start=1):
                print(
                    f"{index}. ID: {row[0]} | Product ID: {row[1]} | Category ID: {row[2]} | Title: {row[3]} | Description: {row[4]} | Price: {row[5]} | stock_quantity: {row[7]} | is_active: {row[8]} | Created_at: {row[9]} |"
                )

        elif table_name == "products":
            for index, row in enumerate(rows, start=1):
                print(
                    f"{index}. ID: {row[0]} | User ID: {row[1]} | Name: {row[2]} | Surname: {row[3]} | Username: {row[4]} | Password: {row[5]} | Phone number: {row[7]} | Balance: {row[8]} | role: {row[9]} | Created_at: {row[10]} |"
                )
