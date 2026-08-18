import sqlite3
from config import conf
import os
from account import Account

def create_db():
    with sqlite3.connect(conf.db_path) as conn:
        cur = conn.cursor()

        #Accounts
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Accounts(
            ID INTEGER PRIMARY KEY AUTOINCREMENT, 
            Name TEXT NOT NULL,
            Current_Balance REAL NOT NULL DEFAULT 0,
            Interest_Rate REAL NOT NULL DEFAULT 0,
            Rate_Type TEXT NOT NULL,
            Interest_Frequency TEXT NOT NULL,
            Interest_Day TEXT NOT NULL
        );""")

        #Categories
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Categories (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            importance TEXT
        );""")

        #Income
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Income(
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Account_ID INTEGER NOT NULL,
            Name TEXT NOT NULL,
            amount REAL NOT NULL,
            frequency TEXT NOT NULL
        );""")

        #Expenses
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Expenses (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category_id INTEGER,
            amount REAL NOT NULL,
            expense_type TEXT NOT NULL,
            payment_mode TEXT,
            importance TEXT,
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );
        """)

        #Transactions
        cur.execute("""
        CREATE TABLE IF NOT EXISTS Transactions (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            account_id INTEGER NOT NULL,
            category_id INTEGER,
            date TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            FOREIGN KEY (account_id) REFERENCES accounts(id),
            FOREIGN KEY (category_id) REFERENCES categories(id)
        );
        """)

def insert_account(account:Account):
    with sqlite3.connect(conf.db_path) as conn:
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO Accounts(
        Name,
        Current_Balance,
        Interest_Rate,
        Rate_Type,
        Interest_Frequency,
        Interest_Day
        ) VALUES (?,?,?,?,?,?)
        """,
        (account.name, account.balance, account.interest_rate, account.rate_type, account.interest_frequency, account.interest_day))


def get_accounts():
    with sqlite3.connect(conf.db_path) as conn:
        cur = conn.cursor()
        query = cur.execute("""
        SELECT * FROM Accounts
        """)
        return query.fetchall()

if __name__ == "__main__":
    if not (os.path.exists(conf.db_path)):
        create_db()
    else:
        os.remove(conf.db_path)
        create_db()
