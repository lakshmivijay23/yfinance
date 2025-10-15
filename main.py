import yfinance as yf
import matplotlib.pyplot as plt

# Define tickers
tickers = {
    "Apple (AAPL)": yf.Ticker("AAPL"),
    "Tesla (TSLA)": yf.Ticker("TSLA")
}

# Set the time period for data
period = "3mo"  # Last 3 months

plt.figure(figsize=(12, 6))
for name, ticker in tickers.items():
    hist = ticker.history(period=period)
    plt.plot(hist.index, hist["Close"], label=name)

# Add chart formatting
plt.title("Stock Price Graph - Last 3 Months")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.grid(True)
plt.tight_layout()
# plt.show()

plt.savefig("stock_price.png", dpi=300)  # Saves as PNG with high resolution
plt.show()

