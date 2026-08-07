from menu.menu_user import menu_user, profile_user
from services.services_user import (
    add_product,
    change_password,
    change_product_quantity,
    clear_cart,
    edit_profil,
    ordering,
    orfer_history,
    remove_product,
    search_by_name,
    sort_by_category,
    top_up_balance,
    view_cart,
    view_product,
    view_product_by_id,
    view_profil,
)


def panel_user(user_id, user_username):
    while True:
        print(menu_user())
        choise = input(">>> ")
        if choise == "0":
            break
        elif choise == "1":
            while True:
                print(profile_user())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(view_profil())
                elif choise == "2":
                    print(edit_profil())
                elif choise == "3":
                    print(change_password())
                elif choise == "4":
                    print(top_up_balance())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "2":
            while True:
                print(profile_user())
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
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "3":
            while True:
                print(profile_user())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(view_cart())
                elif choise == "2":
                    print(add_product())
                elif choise == "3":
                    print(change_product_quantity())
                elif choise == "4":
                    print(remove_product())
                elif choise == "5":
                    print(clear_cart())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "4":
            print(ordering())

        elif choise == "5":
            print(orfer_history())

        else:
            print("Boshqa bo'limni tanladingiz.")