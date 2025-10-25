import numpy as np
import yfinance as yf

class values:
    def __init__(self, tickers):
        self.tickers = tickers
    
    def download_data(self):
        data = yf.download(tickers=self.tickers)["Close"]
        return data.dropna()
    
    def spot_prices(data):
        return data.iloc[-1]

class FuturesPricingEngine:
    def __init__(self, spot_prices, risk_free_rate, time_to_maturity) -> None:
        self.spot_prices = spot_prices
        self.risk_free_rate = risk_free_rate
        self.time_to_maturity = time_to_maturity

    def calculate_futures_prices(self):
        futures_prices = self.spot_prices * np.exp(self.risk_free_rate * self.time_to_maturity)
        return futures_prices

if __name__ == "__main__":
    data = values(tickers=["AAPL", "MSFT", "GOOGL"]).download_data()
    spot_prices = values.spot_prices(data)
    engine = FuturesPricingEngine(spot_prices=spot_prices, risk_free_rate=0.041, time_to_maturity=1)
    futures_prices = engine.calculate_futures_prices()
    print(futures_prices)
    


