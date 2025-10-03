import yfinance as yf
import pandas as pd
import numpy as np
import requests


class Stock:
    def __init__(self, ticker = None, session=None):
        self.session = session
        if ticker is None:
            raise ValueError('ticker must be provided')
        self.ticker = ticker
        stock_info = yf.Ticker(self.ticker).info

        self.company_name = stock_info.get("longName", "Unknown")
        self.exchange = stock_info.get("exchange", "Unknown")
        self.current_price = stock_info.get("currentPrice")
        self.market_cap = stock_info.get("marketCap")
        self.dividend_yield = stock_info.get("dividendYield")
        self.high_52_weeks = stock_info.get("fiftyTwoWeekHigh")
        self.low_52_weeks = stock_info.get("fiftyTwoWeekLow")
        self.sector = stock_info.get("sector", "Unknown")
        self.pe_ratio = stock_info.get("forwardPE")

    def price(self, time_period):
        price = yf.Ticker(self.ticker)
        return price.history(period = time_period)

#session = requests.Session()
#Nvidia = Stock("NVDA",session=session )
#a = pd.DataFrame(Nvidia.price('1mo'))

#print(a)
