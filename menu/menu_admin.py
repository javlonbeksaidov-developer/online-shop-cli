def menu_admin():
    return """
>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
    Admin panel | Welcome
>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

1. Profile
2. Product management
3. Category management
4. Order management
5. User management
6. Statistics

0. exit
"""


def profile_admin():
    return """
=============================
    Admin panel | Profil
=============================

1. View personal information
2. Edit personal information
3. Change password

0. Back
"""


def menu_admin_product():
    return """
=============================
    Admin panel | Product
=============================

1. Add new product
2. Update product
3. Delete product
4. Show product

0. Back
"""


def menu_admin_category():
    return """
=============================
    Admin panel | Category
=============================

1. Add new category
2. Update category
3. Delete category
4. Show category

0. Back
"""


def menu_admin_order():
    return """
=============================
    Admin panel | Order
=============================

1. Show order

0. Back
"""


def menu_admin_user():
    return """
=============================
    Admin panel | User
=============================

1. Add new user
2. Block / Unblock user
3. Granting Admin rights to a user

0. Back
"""


def menu_admin_statistic():
    return """
=============================
    Admin panel | Statistics
=============================

1. Total Revenue (Daily, Weekly, Monthly)
2. Total number of users
3. Total number of orders
4. Total number of category

0. Back
"""
