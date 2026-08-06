from menu.menu import menu_start
from panel.panel_admin import panel_admin
from panel.panel_guest import panel_guest
from panel.panel_user import panel_user
from services.services_auth import login, register


def main():
    while True:
        print(menu_start())
        choise = input(">>> ")
        if choise == "0":
            print("The end")
            break
        elif choise == "1":
            user_id, user_username, user_role = login()
            if user_role == "admin":
                panel_admin(user_id, user_username)
            else:
                panel_user(user_id, user_username)

        elif choise == "2":
            print(register())

        elif choise == "3":
            panel_guest()


if __name__ == "__main__":
    main()
