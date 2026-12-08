import yfinance as yf
from dotenv import load_dotenv
import os
import news_api
from time import sleep
from alpaca.trading.client import TradingClient
from alpaca.trading.requests import GetAssetsRequest

load = load_dotenv("C:\\Akash\\Coding\\the_shit\\api.env")
api_key = os.getenv("API_KEY")
secret = os.getenv("API_SECRET")


trading_client = TradingClient(api_key= api_key, secret_key=secret, paper= True)

# Get our account information.
account = trading_client.get_account()

from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from datetime import datetime
import pandas as pd

# no keys required for crypto data
client = StockHistoricalDataClient(api_key= api_key, secret_key=secret)

request_params = StockBarsRequest(
                        symbol_or_symbols=["AAPL", "NVDA"],
                        timeframe=TimeFrame.Minute,
                        start=datetime.strptime("2026-12-06", "%Y-%m-%d")
                        )

bars = client.get_stock_bars(request_params)

def new_dataset():
    columns = ['min_1_open','min_1_close','min_1_high',"min_1_low",'min_2_open','min_2_close','min_2_high',"min_2_low",'min_3_open','min_3_close','min_3_high',"min_3_low",
                        'min_4_open','min_4_close','min_4_high',"min_4_low",'min_5_open','min_5_close','min_5_high',"min_5_low",'min_6_open','min_6_close','min_6_high',"min_6_low",
                        'min_7_open','min_7_close','min_7_high',"min_7_low",'min_8_open','min_8_close','min_8_high',"min_8_low",'min_9_open','min_9_close','min_9_high',"min_9_low",
                        'min_10_open','min_10_close','min_10_high',"min_10_low","headlines"]
    
    data = pd.DataFrame(columns=columns)
    data.to_csv("stock_data.csv", index=False)

while(1):
    client = StockHistoricalDataClient(api_key= api_key, secret_key=secret)
    database = pd.read_csv("stock_data.csv")
    request_params = StockBarsRequest(
                            symbol_or_symbols=["AAPL", "NVDA"],
                            timeframe=TimeFrame.Minute,
                            start=datetime.strptime("2026-12-06", "%Y-%m-%d")
                            )

    bars = client.get_stock_bars(request_params)
    bars = bars.df
    length = len(database)
    print(bars.loc["AAPL"].iloc[1004]["open"])
    for i in range(1005,1015):
        database.loc[length,f"min_{i-1004}_open"] = bars.loc["AAPL"].iloc[i]["open"]
        database.loc[length,f"min_{i-1004}_close"] = bars.loc["AAPL"].iloc[i]["close"]
        database.loc[length,f"min_{i-1004}_high"] = bars.loc["AAPL"].iloc[i]["high"]
        database.loc[length,f"min_{i-1004}_low"] = bars.loc["AAPL"].iloc[i]["low"]
    news = news_api.newsAPI()
    database.loc[length,f"headlines"] = news.get_news("AAPL")
    database.to_csv("stock_data.csv", index=False)
    sleep(600)



