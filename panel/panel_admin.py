from menu.menu_admin import (
    menu_admin,
    menu_admin_category,
    menu_admin_order,
    menu_admin_product,
    menu_admin_statistic,
    menu_admin_user,
    profile_admin,
)
from services.services_admin import (
    add_new_category,
    add_new_product,
    add_new_user,
    be_admin,
    block_unblock_user,
    change_password,
    delete_category,
    delete_product,
    edit_profil,
    show_category,
    show_order,
    show_product,
    total_category,
    total_orders,
    total_revenue,
    total_users,
    update_category,
    update_product,
    view_profil,
)


def panel_admin(user_id, user_username):
    while True:
        print(menu_admin())
        choise = input(">>> ")
        if choise == "0":
            break
        elif choise == "1":
            while True:
                print(profile_admin())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(view_profil())
                elif choise == "2":
                    print(edit_profil())
                elif choise == "3":
                    print(change_password())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "2":
            while True:
                print(menu_admin_product())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(add_new_product())
                elif choise == "2":
                    print(update_product())
                elif choise == "3":
                    print(delete_product())
                elif choise == "4":
                    print(show_product())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "3":
            while True:
                print(menu_admin_category())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(add_new_category())
                elif choise == "2":
                    print(update_category())
                elif choise == "3":
                    print(delete_category())
                elif choise == "4":
                    print(show_category())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "4":
            while True:
                print(menu_admin_order())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(show_order())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "5":
            while True:
                print(menu_admin_user())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(add_new_user())
                elif choise == "2":
                    print(block_unblock_user())
                elif choise == "3":
                    print(be_admin())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        elif choise == "6":
            while True:
                print(menu_admin_statistic())
                choise = input(">>> ")
                if choise == "0":
                    break
                elif choise == "1":
                    print(total_revenue())
                elif choise == "2":
                    print(total_users())
                elif choise == "3":
                    print(total_orders())
                elif choise == "4":
                    print(total_category())
                else:
                    print("Boshqa bo'limni tanladingiz.")

        else:
            print("Boshqa bo'limni tanladingiz.")
