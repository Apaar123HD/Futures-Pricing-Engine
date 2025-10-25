import streamlit as st
import pandas as pd
from main import values, FuturesPricingEngine

if __name__ == "__main__":

    st.title("Futures Pricing Engine")
    st.write("")
    tickers = st.text_input("Enter tickers (comma separated):", "AAPL,MSFT,GOOGL").split(",")

    risk_free_rate = st.number_input("Enter risk-free interest rate (as a decimal):", value=float(0.041),)
    time_to_maturity = st.number_input("Enter time to maturity (in years):", value=float(1))
    if st.button("Calculate Futures Prices", use_container_width=True):
        data = values(tickers=[ticker.strip() for ticker in tickers]).download_data()
        spot_prices = values.spot_prices(data)
        engine = FuturesPricingEngine(spot_prices=spot_prices, risk_free_rate=risk_free_rate, time_to_maturity=time_to_maturity)
        futures_prices = engine.calculate_futures_prices()
    
        st.subheader("Futures Prices", divider="blue")
        df = pd.DataFrame({
            "Spot Prices": spot_prices,
            "Futures Prices": futures_prices
        })
        st.dataframe(df, use_container_width=True)

