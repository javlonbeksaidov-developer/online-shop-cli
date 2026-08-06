from menu.menu_user import menu_user


def panel_user(user_id, user_username):
    while True:
        print(menu_user())
        choise = input(">>> ")
        if choise == "0":
            break