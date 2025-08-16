import yaml, pandas as pd, numpy as np, ccxt
from datetime import datetime

# Paper trading bot skeleton
class PaperBroker:
    def __init__(self, initial_cash=10000.0):
        self.cash = initial_cash
        self.position = 0.0
        self.entry_price = None
        self.entry_atr = None
    def buy(self, price, size):
        cost = price * size
        if cost > self.cash:
            raise Exception('Not enough cash')
        self.cash -= cost
        self.position += size
        self.entry_price = price
    def sell_all(self, price):
        pnl = (price - self.entry_price) * self.position
        self.cash += price * self.position
        self.position = 0.0
        self.entry_price = None
        return pnl

def run_paper(cfg):
    exchange_id = cfg.get('exchange','kraken')
    ex = getattr(ccxt, exchange_id)({'enableRateLimit': True})
    symbol = cfg.get('symbol','BTC/USDT')
    print(f'Paper run for {symbol} started (dummy demo)')

if __name__ == '__main__':
    cfg = yaml.safe_load(open('config.yaml'))
    run_paper(cfg)
