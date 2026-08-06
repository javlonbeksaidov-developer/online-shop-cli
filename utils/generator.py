import random

from database.database import select_table

DATA_USERS = "users"


def generator_id(number):
    rows = select_table(DATA_USERS)

    min_value = 10 ** (number - 1)
    max_value = 10**number - 1

    ids = {row[1] for row in rows}

    while True:
        new_id = random.randint(min_value, max_value)

        if new_id not in ids:
            return new_id


def generator_username(name, surname):
    rows = select_table(DATA_USERS)

    usernames = {row[4] for row in rows}
    while True:
        number = generator_id(6)
        username = name + surname + str(number)

        if username not in usernames:
            return username


def generator_password():
    return 12345678


def check_generator_id():
    id = generator_id()
