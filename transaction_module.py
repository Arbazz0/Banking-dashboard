# transaction.py
import pandas as pd
from datetime import datetime
import os

class Transaction:
    FILE = "data/transactions.csv"

    def add_transaction(self, acc_name, amount, t_type, category):
        new_data = pd.DataFrame([{
            "account": acc_name,
            "amount": amount,
            "type": t_type,
            "category": category,
            "date": datetime.now()
        }])

        if os.path.exists(self.FILE):
            df = pd.read_csv(self.FILE)
            df = pd.concat([df, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv(self.FILE, index=False)
        self.update_balance(acc_name, amount, t_type)
    def update_balance(self, acc_name, amount, t_type):
        acc_file = "data/accounts.csv"
        if os.path.exists(acc_file):
            df = pd.read_csv(acc_file)
            if acc_name in df['name'].values:
                idx = df[df['name'] == acc_name].index[0]
                if t_type == "deposit":
                    df.at[idx, 'balance'] += amount
                else:
                    df.at[idx, 'balance'] -= amount
                df.to_csv(acc_file, index=False)

            else:
                print("Account not found")
        else:
            print("No accounts found")
            