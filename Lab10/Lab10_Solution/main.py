import pandas as pd 

def task1_load_explore():
    prices_df = pd.read_csv("prices.csv")
    trades_df = pd.read_csv("trades.csv")
    
    print("Prices Data")
    print(prices_df.head())
    print("Trades Data")
    print(trades_df.head())
    
    print("Prices dimensions", prices_df.shape)
    print("Prices columns", prices_df.columns)
    print(prices_df.dtypes)
    
    print("Trade dimensions", trades_df.shape)
    print("Trade columns", trades_df.columns)
    print(trades_df.dtypes)
    
    print("Missing values in prices")
    print(prices_df.isnull().sum())
    
    print("Missive values in trades")
    print(trades_df.isnull().sum())
    
    return prices_df, trades_df


def task2_group_trades(trades_df):
    stock_groups = trades_df.groupby("stock")
    total_quantity = stock_groups["qty"].sum()
    print("Total quantity by stock")
    print(total_quantity)
    
    average_quantity = stock_groups["qty"].mean()
    print("Average quantity by stock")
    print(average_quantity)
    
    trade_count = stock_groups["trade_id"].count()
    print("Number of trades by stock")
    print(trade_count)
    
    stock_results = pd.DataFrame({
        "Total Quantity": total_quantity,
        "Average Quantity": average_quantity,
        "Number of Trades": trade_count
    })
    print(stock_results)
    
    date_groups = trades_df.groupby("purchase_date")
    date_total = date_groups["qty"].sum()
    date_count = date_groups["trade_id"].count()
    date_average = date_groups["qty"].mean()
    
    date_results = pd.DataFrame({
        "Total Quantity": date_total,
        "Number of Trades": date_count,
        "Average Quantity": date_average
    })
    print(date_results)
    
    return stock_results, date_results

def task3_group_prices(prices_df):
    stock_groups = prices_df.groupby("stock")
    
    average_price = stock_groups["price"].mean()
    print("Average price by stock")
    print(average_price)
    
    minimum_price = stock_groups["price"].min()
    maximum_price = stock_groups["price"].max()
    
    price_results = stock_groups["price"].agg(
    ["mean", "min", "max"])
    
    price_results["range"] = (
        price_results["max"] - price_results["min"]
    )
    
    print("price results")
    print(price_results)
    
    highest_average = price_results["mean"].idxmax()
    widest_range = price_results["range"].idxmax()
    print("stock with highest avg price", highest_average)
    print("stock with widest price range", widest_range)
    
    return price_results


def task4_group_multiple_columns(trades_df):
    groups = trades_df.groupby(["stock", "purchase_date"])
    
    total_quantity = groups["qty"].sum()
    
    trade_count = groups["trade_id"].count()
    
    average_quantity = groups["qty"].mean()
    
    results = pd.DataFrame({
        "Total Quantity": total_quantity,
        "Number of Trades": trade_count,
        "Average Quantity": average_quantity
    })
    print(results)
    
    return results 