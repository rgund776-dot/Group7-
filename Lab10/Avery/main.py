import pandas as pd

def task1_load_explore():
    prices_df = pd.read_csv('prices.csv')
    trades_df = pd.read_csv('trades.csv')
    return prices_df, trades_df

def task2_group_trades(trades_df):
    by_stock = trades_df.groupby("stock").agg(
        total_qty=("qty", "sum"),
        avg_qty=("qty", "mean"),
        trade_count=("trade_id", "count"), 
    )
    by_date = trades_df.groupby("purchase_date").agg(
        total_qty=("qty", "sum"),
        trade_count=("trade_id", "count"), 
        avg_qty=("qty", "mean"),
    )
    return by_stock, by_date




def task3_group_prices(prices_df):
    result = prices_df.groupby("stock")["price"].agg(["mean", "min", "max"])
    result.columns = ["avg_price", "min_price", "max_price"]
    result["price_range"] = result["max_price"] - result["min_price"]
    return result

def task4_group_multiple_columns(trades_df):
    return trades_df.groupby(["stock", "purchase_date"]).agg(
        total_qty=("qty", "sum"),
        trade_count=("trade_id", "count"),
        avg_qty=("qty", "mean"),
    )
