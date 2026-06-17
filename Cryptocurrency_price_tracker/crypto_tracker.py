from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
from datetime import datetime

# Use manually downloaded ChromeDriver
service = Service(
    r"C:\chromedriver\chromedriver148\chromedriver-win64\chromedriver.exe"
)

driver = webdriver.Chrome(service=service)

# Open CoinMarketCap
driver.get("https://coinmarketcap.com/")

# Wait for page to load completely
time.sleep(10)

# Get all table rows
rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

data = []

for row in rows:
    try:
        cols = row.find_elements(By.TAG_NAME, "td")

        if len(cols) < 8:
            continue

        # Coin name
        coin_name = cols[2].find_element(By.TAG_NAME, "p").text.strip()

        # Skip indexes and non-crypto entries
        skip_words = ["Index", "DTF"]

        if any(word in coin_name for word in skip_words):
            continue

        price = cols[3].text.strip()
        change_24h = cols[5].text.strip()
        market_cap = cols[7].text.strip()

        data.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            coin_name,
            price,
            change_24h,
            market_cap
        ])

        # Only Top 10 cryptocurrencies
        if len(data) == 10:
            break

    except Exception:
        continue

# Close browser
driver.quit()

# Create DataFrame
df = pd.DataFrame(
    data,
    columns=[
        "Timestamp",
        "Coin Name",
        "Price (USD)",
        "24h Change",
        "Market Cap"
    ]
)

# Save CSV
df.to_csv("crypto_prices.csv", index=False)

print("\n========== TOP 10 CRYPTOCURRENCIES ==========\n")
print(df)

print("\nCSV file saved successfully!")