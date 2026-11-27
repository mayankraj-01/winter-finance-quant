import yfinance as yf

data = yf.download("TCS.NS", period="1mo")
print(data[["Open", "High", "Low", "Close", "Volume"]].tail())