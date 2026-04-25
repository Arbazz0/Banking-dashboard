import streamlit as st

st.set_page_config(page_title="Banking Dashboard", layout="wide")

from account import Account
from transaction_module import Transaction
from analytics_module import Analytics

st.title("🏦 Banking System Dashboard")

# 🌙 Dark Mode Toggle (SIDEBAR)
dark_mode = st.sidebar.toggle("🌙 Dark Mode")

if dark_mode:
    st.markdown("""
        <style>
        /* Main background */
        .stApp {
            background-color: #0E1117;
            color: white;
        }

        /* Cards */
        div[data-testid="stMetric"] {
            background-color: #1E1E1E;
            padding: 15px;
            border-radius: 10px;
        }

        /* Text */
        h1, h2, h3, h4, h5, h6, p, label {
            color: white !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #111827;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp {
            background-color: #f5f7fa;
        }

        div[data-testid="stMetric"] {
            background-color: white;
            padding: 15px;
            border-radius: 10px;
            box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
        }
        </style>
    """, unsafe_allow_html=True)

# 📌 Sidebar Menu
menu = st.sidebar.selectbox("Menu", [
    "Create Account",
    "Transaction",
    "Dashboard",
    "accounts",
    "Account_details"
], key="main_menu")


acc = Account()
txn = Transaction()
an = Analytics()

# ---------------------------
# Create Account
# ---------------------------
if menu == "Create Account":
    st.header("Create Account")

    name = st.text_input("Name")
    balance = st.number_input("Initial Balance", min_value=0.0)

    if st.button("Create"):
        if name:
            st.success(acc.create_account(name, balance))
        else:
            st.warning("Enter name")

# ---------------------------
# Transactions
# ---------------------------
elif menu == "Transaction":
    st.header("Add Transaction")

    accounts_df = acc.get_all_accounts()

    if not accounts_df.empty:
        name = st.selectbox("Select Account", accounts_df["name"], key="txn_account")

        amount = st.number_input("Amount", min_value=1.0)
        t_type = st.selectbox("Type", ["deposit", "withdraw"])
        category = st.selectbox("Category", ["food", "shopping", "rent", "other"])

        if st.button("Submit"):
            txn.add_transaction(name, amount, t_type, category)
            st.success("Transaction added")
    else:
        st.warning("No accounts found")

# ---------------------------
# Dashboard
# ---------------------------
elif menu == "Dashboard":
    st.markdown("## 📊 Analytics Dashboard")
    st.caption("Real-time financial insights & spending analysis")

    df = an.load_data()

    if df.empty:
        st.warning("⚠️ No data available. Add transactions to see insights.")
        st.info("👉 Go to 'Transaction' tab and add some data to unlock analytics.")
    else:
        # 💎 Top Metrics
        col1, col2, col3 = st.columns(3)

        col1.metric("💸 Total Spending", f"₹ {an.total_spending():,.0f}")
        col2.metric("📊 Transactions", f"{len(df):,}")
        col3.metric("👥 Users", f"{df['account'].nunique():,}")

        st.divider()

        # 📊 Charts Side by Side
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📊 Category Spending")
            st.bar_chart(an.category_analysis(), use_container_width=True)

        with col2:
            st.subheader("👤 Spending per User")
            st.bar_chart(an.user_spending(), use_container_width=True)

        st.divider()

        # 🥧 Pie Chart
        import matplotlib.pyplot as plt

        st.subheader("🥧 Spending Distribution by Category")

        category_data = an.category_analysis()

        if not category_data.empty:
            fig, ax = plt.subplots()
            ax.pie(category_data, labels=category_data.index, autopct='%1.1f%%')
            ax.set_facecolor('#0E1117' if dark_mode else 'white')
            st.pyplot(fig)
        else:
            st.info("No category data available for chart")


        # 🔍 User Filter
        st.subheader("🔍 User Insights")

        user = st.selectbox("👤 Select User", df["account"].unique(), key="user_filter")

        user_data = df[(df["account"] == user) & (df["type"] == "withdraw")]

        st.metric("💰 User Spending", f"₹ {user_data['amount'].sum():,.0f}")

        # 📋 Raw Data
        st.subheader("Transaction Data")
        st.dataframe(df, use_container_width=True)

        spending_df = df[df['type'] == 'withdraw']

        import pandas as pd

        st.subheader("📈 Spending Trend Over Time")

        df['date'] = pd.to_datetime(df['date'])

        spending_df = df.copy()

        trend = df.groupby([df['date'].dt.hour, 'type'])['amount'].sum().unstack().fillna(0)
        
        st.line_chart(trend, use_container_width=True)

elif menu == "accounts":
    #show all accounts
    st.header("All Accounts")
    accounts_df = acc.get_all_accounts()
    if not accounts_df.empty:
        st.dataframe(accounts_df)
    else:
        st.warning("No accounts found")
elif menu == "Account_details":
    st.header("Account Details")
    accounts_df = acc.get_all_accounts()
    if not accounts_df.empty:
        name = st.selectbox("Select Account", accounts_df["name"], key="details_account")
        account_data = accounts_df[accounts_df["name"] == name]
        st.dataframe(account_data)
    else:
        st.warning("No accounts found")
