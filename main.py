from account import Account
from data import get_accounts, insert_account
import datetime

if __name__ == "__main__":
    date = datetime.datetime.now()
    formatted = date.strftime("%d/%m")

    test_account = Account("Flex Saver", 500, 5.5, "Variable", "Annually", formatted)
    print(test_account)
    insert_account(test_account)
    accounts = get_accounts()
    for account in accounts:
        print(account)