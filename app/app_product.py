from utils.generator import generator_id


# CREATE TABLE products (id INTEGER PRIMARY KEY AUTOINCREMENT, product_id VARCHAR(12) NOT NULL, category_id INT REFERENCES categories(id) ON DELETE SET NULL, title VARCHAR(150) NOT NULL, description TEXT, price decimal(10,2) NOT NULL, stock_quantity INTEGER DEFAULT 0, is_active boolean DEFAULT true, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
class Product:
    def __init__(self, category_id, title, description, price, stock_quantity, is_active=True):
        self.product_id = str(generator_id(12))
        self.category_id = category_id
        self.title = title
        self.description = description
        self.price = price
        self.stock_quantity = stock_quantity
        self.is_active = is_active

    def to_dict(self):
        return {
            "product_id" : self.product_id,
            "category_id" : self.category_id,
            "title" : self.title,
            "description" : self.description,
            "price" : self.price,
            "stock_quantity" : self.stock_quantity,
            "is_active" : self.is_active
        }
