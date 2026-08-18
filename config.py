import json
class Config:
    def __init__(self):
        with open("config.json", "r") as file:
                    environment = json.loads(file.read())
                    self.db_path = environment["DB_PATH"]
                    self.currency_symbol = environment["CURRENCY_SYMBOL"]

conf = Config()