from app.app_user import User
from database.database import insert_table, select_table
from utils.input_form import input_form_user, input_login_form

DATA_USERS = "users"


def login():
    rows = select_table(DATA_USERS)

    username, password = input_login_form()

    for row in rows:
        if row[4] == username and row[5] == password:
            return row[1], row[4], row[8]
    return None


def register():
    name, surname, phone = input_form_user()
    user = User(name=name, surname=surname, phone=phone)
    data = user.to_dict()
    insert_table(DATA_USERS, data)
    return f"Succes, Username: {data["username"]}, password: {data["password"]}."
