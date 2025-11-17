import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

def scrape_crypto_data():
    url = "https://coinmarketcap.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    crypto_data = []
    table_rows = soup.find_all("tr")

    for row in table_rows[1:11]:  
        cols = row.find_all("td")
        if len(cols) < 7:
            continue

        # Extract coin symbol, price, 24h change, and market cap
        name = cols[2].find("p", class_="coin-item-symbol").text.strip()   
        price = cols[3].find("span").text.strip()                         
        change_24h = cols[4].text.strip()                                 
        market_cap = cols[7].text.strip()                                  

        crypto_data.append({
            "Name": name,
            "Price (USD)": price,
            "24h Change": change_24h,
            "Market Cap": market_cap
        })

    return crypto_data

portfolio = {
    'BTC': 0.005,
    'ETH': 0.2,
    'SOL': 3,
    'DOGE': 500,
    'ADA': 50
}


# ---- Display and Save Data ----
def main():
    print("\n📊 Fetching Real-Time Cryptocurrency Prices (USD)...\n")
    crypto_data = scrape_crypto_data()


    # Convert data to a DataFrame for a clean display
    df = pd.DataFrame(crypto_data)
    print(df.to_string(index=False))

    # Portfolio Value Calculation
    total_value = 0.0
    for coin in crypto_data:
        name = coin["Name"]
        if name in portfolio:
            try:
                # Remove $ and commas to convert string to float
                price_usd = float(coin["Price (USD)"].replace("$", "").replace(",", ""))
                total_value += price_usd * portfolio[name]
            except ValueError:
                continue

    print(f"\n💰 Total Portfolio Value: ${total_value:,.2f}")

    # Save results to CSV
    filename = f"crypto_prices_usd_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"
    df.to_csv(filename, index=False)
    print(f"\n✅ Data saved to '{filename}'.")


if __name__ == "__main__":
    main()
