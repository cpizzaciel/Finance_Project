import yfinance as yf
import pandas as pd
import numpy as np
import requests

class FinancialStatements:
    def __init__(self, ticker, session=None):
        self.ticker = ticker
        self.session = session if session else requests.Session()
        self.yf_ticker = yf.Ticker(self.ticker, session=self.session)

    def income_statement(self):
        return self.yf_ticker.financials

    def balance_sheet(self):
        return self.yf_ticker.balance_sheet

    def cash_flow(self):
        return self.yf_ticker.cashflow


# finance_statements = FinancialStatements("NVDA")
# print(finance_statements.income_statement())
# print(finance_statements.balance_sheet())
# print(finance_statements.cash_flow())