from utils.generator import generator_id


# CREATE TABLE category (id INTEGER PRIMARY KEY AUTOINCREMENT, category_id VARCHAR(4) UNIQUE NOT NULL, name VARCHAR(100) UNIQUE NOT NULL, description TEXT)
class Category:
    def __init__(self, name, description):
        self.category_id = str(generator_id(4))
        self.name = name
        self.description = description

    def to_dict(self):
        return {
            "category_id" : self.category_id, 
            "name" : self.name,
            "description" : self.description
        }

