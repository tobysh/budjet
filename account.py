from config import conf

cs = conf.currency_symbol
class Account:
    def __init__(self, name:str, balance:float=0, interest_rate:float=0, rate_type:str="Variable", interest_frequency:str="Monthly", interest_day:str="01/01"):
        self.name = name
        self.balance = balance
        self.interest_rate = interest_rate
        self.rate_type = rate_type
        self.interest_frequency = interest_frequency
        self.interest_day = interest_day

    def __str__(self):
        return f"""
---Account Overview---
Account name: {self.name},
Account balance: {cs}{self.balance},
Interest Rate: {self.interest_rate}%,
Interest Rate Type: {self.rate_type},
Interest Frequency: {self.interest_frequency},
Interest Day: {self.interest_day}
"""