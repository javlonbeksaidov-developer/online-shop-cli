from utils.generator import generator_id, generator_password, generator_username


# CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id VARCHAR(8) UNIQUE NOT NULL, name VARCHAR(50), surname VARCHAR(50), username VARCHAR(77) UNIQUE NOT NULL, password varchar(50) NOT NULL, phone varchar(20), balance decimal(10,2), status VARCHAR(10), role VARCHAR(10), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
class User:
    def __init__(self, name, surname, phone):
        self.user_id = str(generator_id(8))
        self.name = name
        self.surname = surname
        self.username = generator_username(name, surname)
        self.password = generator_password()
        self.phone = phone
        self.balance = 0
        self.status = "active" # or block
        self.role = "user"    # or admin

    def to_dict(self):
        return {
            "user_id" : self.user_id, 
            "name" : self.name, 
            "surname" : self.surname, 
            "username" : self.username, 
            "password" : self.password, 
            "phone" : self.phone, 
            "balance" : self.balance, 
            "status" : self.status, 
            "role" : self.role, 
        }
