from utils.generator import generator_id


# CREATE TABLE orders (id INTEGER PRIMARY KEY AUTOINCREMENT, order_id VARCHAR(10) UNIQUE NOT NULL, user_id INT REFERENCES users(id) ON DELETE CASCADE, total_amount DECIMAL(10, 2) NOT NULL, shipping_address TEXT NOT NULL, status VARCHAR(50), created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
class Order:
    def __init__(self, user_id, total_amount, shipping_address, status):
        self.order_id = generator_id(10)
        self.user_id = user_id
        self.total_amount = total_amount
        self.shipping_address = shipping_address
        self.status = status    # 'Pending', 'Processing', 'Completed', 'Cancelled'

    def to_dict(self):
        return {
            "order_id" : self.order_id,
            "user_id" : self.user_id,
            "total_amount" : self.total_amount,
            "shipping_address" : self.shipping_address,
            "status" : self.status
        }
