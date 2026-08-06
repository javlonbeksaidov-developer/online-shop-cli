from menu.menu_guest import menu_guest


def panel_guest():
    while True:
        print(menu_guest())
        choise = input(">>> ")
        if choise == "0":
            break
