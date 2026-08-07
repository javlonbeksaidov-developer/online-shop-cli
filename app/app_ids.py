

# CREATE TABLE ids (id INTEGER PRIMARY KEY AUTOINCREMENT, keys varchar(5), value varchar(100))
class Ids:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def to_dict(self):
        return {
            "keys" : self.key,
            "value" : self.value
        }