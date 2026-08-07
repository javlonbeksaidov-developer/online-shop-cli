from menu.menu_guest import menu_guest
from services.services_auth import login, register
from services.services_user import (
    search_by_name,
    sort_by_category,
    view_product,
    view_product_by_id,
)


def panel_guest():
    while True:
        print(menu_guest())
        choise = input(">>> ")
        if choise == "0":
            break
        elif choise == "1":
            print(view_product())
        elif choise == "2":
            print(sort_by_category())
        elif choise == "3":
            print(search_by_name())
        elif choise == "4":
            print(view_product_by_id())
        elif choise == "5":
            print(login())
        elif choise == "6":
            print(register())
        else:
            print("Boshqa bo'limni tanladingiz.")
