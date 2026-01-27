import pandas as pd

def compute_financial_summary(df):
    revenues = df[df["Rev_Cat"] == "Revenue"]
    expenses = df[df["Rev_Cat"] == "Expense"]

    total_revenue = revenues["Total"].sum()
    total_expense = expenses["Total"].sum()
    net_result = total_revenue - total_expense

    top_revenue_sources = (
        revenues.groupby("Item")["Total"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .to_dict()
    )

    return {
        "total_revenue": total_revenue,
        "total_expense": total_expense,
        "net_result": net_result,
        "top_revenue_sources": top_revenue_sources
    }
