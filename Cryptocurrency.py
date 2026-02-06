# Cryptocurrency Price Tracker
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime
import os

def get_crypto_prices(headless=True):
    """Scrape top 10 cryptocurrency data from CoinMarketCap"""
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")

    # Launch Chrome
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    driver.get("https://coinmarketcap.com/")
    time.sleep(8)  # Wait for JavaScript to load

    names, prices, changes, market_caps = [], [], [], []

    try:
        # Only top 10 rows
        rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")[:10]
        for row in rows:
            try:
                name = row.find_element(By.CSS_SELECTOR, "p.coin-item-symbol").text
                price = row.find_element(By.CSS_SELECTOR, "td:nth-child(4) span").text
                change = row.find_element(By.CSS_SELECTOR, "td:nth-child(5) span").text
                market_cap = row.find_element(By.CSS_SELECTOR, "td:nth-child(8) p").text

                names.append(name)
                prices.append(price)
                changes.append(change)
                market_caps.append(market_cap)
            except Exception:
                continue
    except Exception as e:
        print(f"⚠ Error scraping data: {e}")

    driver.quit()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame({
        "Name": names,
        "Price": prices,
        "24h Change": changes,
        "Market Cap": market_caps,
        "Timestamp": [timestamp]*len(names)
    })

    csv_file = "crypto_prices.csv"
    df.to_csv(csv_file, index=False)  # Always overwrite with latest top 10

    print(f"\n Top 10 data updated at {timestamp}")
    print(df)
    print("-" * 80)
    return df


def run_tracker(interval_minutes=5):
    """Runs the tracker repeatedly every X minutes"""
    print(" Starting Cryptocurrency Price Tracker (Top 10 only)...\n")
    while True:
        get_crypto_prices(headless=True)  # Headless for background updates
        print(f" Waiting {interval_minutes} minutes before next update...\n")
        time.sleep(interval_minutes * 60)


if __name__ == "__main__":
    run_tracker(interval_minutes=5)