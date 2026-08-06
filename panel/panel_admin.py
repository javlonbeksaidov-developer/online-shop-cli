from menu.menu_admin import menu_admin


def panel_admin(user_id, user_username):
    while True:
        print(menu_admin())
        choise = input(">>> ")
        if choise == "0":
            break