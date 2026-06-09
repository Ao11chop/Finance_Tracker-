import psycopg2
import pandas as pd
import os

# Replace these with your actual credentials
DB = dict(dbname="personal_finance", user="postgres", password="YOUR_PASSWORD", host="localhost", port=5432)

# Add your bank's keywords here
CATEGORY_MAP = {
    "grocery": "groceries", "whole foods": "groceries",
    "restaurant": "eating_out", "starbucks": "eating_out",
    "uber": "transport", "lyft": "transport",
    "netflix": "entertainment", "spotify": "entertainment",
    "pharmacy": "health", "cvs": "health",
    "electric": "utilities", "internet": "utilities",
    "rent": "rent", "mortgage": "rent",
    "payroll": "income", "salary": "income",
}

# ... (see full script in load_csv.py)