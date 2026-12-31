import pandas as pd

def filter_by_category(df, categories):
    return df[df["Category"].isin(categories)]


def filter_by_region(df, regions):
    return df[df["Region"].isin(regions)]

def filter_by_date(df, start_date, end_date):
    return df[
        (df["Order Date"] >= pd.to_datetime(start_date)) &
        (df["Order Date"] <= pd.to_datetime(end_date))
    ]

def filter_by_sales(df, min_sales, max_sales):
    return df[(df["Sales"] >= min_sales) & (df["Sales"] <= max_sales)]


def search_products(df, search_text):
    if not search_text:
        return df
    return df[df["Product Name"].str.contains(search_text, case=False, na=False)]