import random


def generator_id(number):
    min = 1
    max = 9
    for i in range(number - 1):
        min *= 10
        max += 1
        max = max * 10 - 1

    id = random.randint(min, max)
    return id


def generator_username(name, surname):
    number = generator_id(6)
    username = name + surname + str(number)
    return username


def generator_password():
    return 12345678
