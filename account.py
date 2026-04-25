# account.py
import pandas as pd
import os

class Account:
    FILE = "data/accounts.csv"

    def create_account(self, name, balance):
        new_data = pd.DataFrame([{
            "name": name,
            "balance": balance
        }])

        if os.path.exists(self.FILE):
            df = pd.read_csv(self.FILE)
            df = pd.concat([df, new_data], ignore_index=True)
        else:
            df = new_data

        df.to_csv(self.FILE, index=False)

        return "Account Created Successfully"

    def get_all_accounts(self):
        if os.path.exists(self.FILE):
            return pd.read_csv(self.FILE)
        return pd.DataFrame()
    
    