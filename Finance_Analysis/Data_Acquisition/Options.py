import yfinance as yf
import pandas as pd
import numpy as np
import requests

class Options:
    def __init__(self, ticker = None, session = None):
        if ticker == None:
            raise ValueError('ticker must be provided')
        self.session = session if session else requests.Session()
        self.ticker = ticker
        self.yf_ticker = yf.Ticker(self.ticker, session=self.session)

        # 获取所有可用的期权到期日期
        self.expirations = self.yf_ticker.options
        if not self.expirations:
            raise ValueError("No option expiration dates available for this ticker.")

        # 默认选择第一个到期日（你也可以设计成方法，允许用户选择其他日期）
        self.expiration_date = self.expirations[0]

        # 获取期权链
        self.call_info, self.put_info = self.get_option_chain(self.expiration_date)

    def get_option_chain(self, expiration_date):
        """获取指定到期日的看涨和看跌期权数据"""
        options_chain = self.yf_ticker.option_chain(expiration_date)
        return options_chain.calls, options_chain.puts

    def set_expiration_date(self, expiration_date):
        """更改期权到期日，并更新期权链"""
        if expiration_date not in self.expirations:
            raise ValueError("Invalid expiration date.")
        self.expiration_date = expiration_date
        self.call_info, self.put_info = self.get_option_chain(expiration_date)

        
# session = requests.Session()
# nvidia_options = Options("NVDA", session)
#
# # 查看第一个到期日的看涨和看跌期权数据
# print("Call Options:\n", nvidia_options.call_info)
# print("Put Options:\n", nvidia_options.put_info)
#
# # 更改到期日
# nvidia_options.set_expiration_date(nvidia_options.expirations[1])
# print("Updated Call Options:\n", nvidia_options.call_info)
# print("Updated Put Options:\n", nvidia_options.put_info)