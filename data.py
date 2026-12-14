
import yfinance as yf
import pandas as pd

# Worldwide stock market symbols
stocks = {
    "USA - Apple": "AAPL",
    "USA - Microsoft": "MSFT",
    "USA - Google": "GOOGL",
    "USA - Amazon": "AMZN",
    "USA - Tesla": "TSLA",
    "India - Reliance": "RELIANCE.NS",
    "India - TCS": "TCS.NS",
    "India - Infosys": "INFY.NS",
    "UK - HSBC": "HSBA.L",
    "Japan - Toyota": "7203.T",
    "Germany - BMW": "BMW.DE",
    "France - LVMH": "MC.PA",
    "Hong Kong - Tencent": "0700.HK",
    "China - Alibaba": "BABA",
    "Canada - Shopify": "SHOP.TO"
}

data = []

for company, ticker in stocks.items():
    try:
        stock = yf.Ticker(ticker)
        history = stock.history(period="5d")

        if not history.empty:
            latest = history.iloc[-1]
            previous = history.iloc[-2] if len(history) > 1 else latest

            price = latest["Close"]
            change = price - previous["Close"]
            percent = (change / previous["Close"]) * 100 if previous["Close"] else 0

            data.append({
                "Company": company,
                "Ticker": ticker,
                "Price": round(price, 2),
                "Change": round(change, 2),
                "Change %": round(percent, 2)
            })

    except Exception as e:
        print(f"Error fetching {ticker}: {e}")

# Create worldwide stock market table
df = pd.DataFrame(data)

print("\nWORLDWIDE STOCK MARKET DATA\n")
print(df.to_string(index=False))

# Export data to CSV
df.to_csv("worldwide_stocks.csv", index=False)

print("\nData saved to worldwide_stocks.csv")
