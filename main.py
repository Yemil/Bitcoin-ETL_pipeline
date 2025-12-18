import requests
import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
import time

# 1. THE CONNECTION
# This tells Python: "Knock on door 5432, use password 'password', and look for db 'crypto_db'"
db_connection_str = 'postgresql://postgres:password@timescaledb:5432/crypto_db'
db_connection = create_engine(db_connection_str)

print("I am connecting to the database...")
while True:
# 2. THE EXTRACTION (What you already built)
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
    response = requests.get(url)
    data = response.json()
    price = data['bitcoin']['usd']

# 3. THE TRANSFORMATION (Preparing the row)
# We create a mini-table (DataFrame) with 2 columns: Time and Price
    df = pd.DataFrame({
        'time': [datetime.now()],
        'price': [price]
    })

    print(f"Current Bitcoin Price: ${price}")

    # 4. THE LOAD (Saving to Docker)
    # 'if_exists='append'' means: "If the table exists, add to it. If not, create it."
    df.to_sql('bitcoin_prices', db_connection, if_exists='append', index=False)

    print("✅ Success! Data saved to the database.")
    time.sleep(60)