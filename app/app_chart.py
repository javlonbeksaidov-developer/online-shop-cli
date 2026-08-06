from utils.generator import generator_id


# CREATE TABLE cart (id INTEGER PRIMARY KEY AUTOINCREMENT, card_id VARCHAR(10) UNIQUE NOT NULL, user_id INT REFERENCES users(id) ON DELETE CASCADE, product_id INT REFERENCES products(id) ON DELETE CASCADE, quantity INT NOT NULL DEFAULT 1, price decimal(10,2) NOT NULL, stock_quantity INTEGER DEFAULT 0, added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
class Cart:
    def __init__(self, user_id, product_id, quantity, price, stock_quantity):
        self.card_id = generator_id(10)
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity
        self.price = price
        self.stock_quantity = stock_quantity