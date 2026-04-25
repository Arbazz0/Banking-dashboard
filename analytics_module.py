# analytics.py
import pandas as pd
import os

class Analytics:
    FILE = "data/transactions.csv"

    def load_data(self):
        if os.path.exists(self.FILE):
            df = pd.read_csv(self.FILE)

            # 🔥 Fix amount column
            df = df[df['amount'] < 1000000]

            return df

        return pd.DataFrame()

    def total_spending(self):
        df = self.load_data()
        return df[df['type'] == 'withdraw']['amount'].sum()

    def category_analysis(self):
        df = self.load_data()
        # 🔥 Only withdrawals
        df = df[df['type'] == 'withdraw']
        return df.groupby('category')['amount'].sum()
    
    def user_spending(self):
        df = self.load_data()
        df = df[df['type'] == 'withdraw']
        return df.groupby('account')['amount'].sum()