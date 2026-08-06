

def input_form_user():
    name = input("Name: ")
    surname = input("Surname: ")

    while True:
        try:
            phone = int(input("Phone number: "))
            if len(str(phone)) == 9:
                break
        except ValueError:
            print("ValueError")

    return name, surname, phone


def input_login_form():
    username = input("Username: ")
    password = input("Password: ")
    return username, password