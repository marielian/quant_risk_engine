# generate_data.py
import pandas as pd
import numpy as np

def generate_messy_csv(filename="trades.csv", rows=1_000_000):
    print(f"Generating {rows} rows of messy data...")
    
    # 1. Generate IDs (some duplicates)
    ids = np.random.randint(1000, 999999, size=rows)
    
    # 2. Generate Sectors
    sectors = np.random.choice(['Tech', 'Energy', 'Finance', 'Healthcare'], size=rows)
    
    # 3. Generate Prices (some NaNs)
    prices = np.random.uniform(10.0, 500.0, size=rows)
    # Inject 5% NaNs (Missing Data)
    prices[np.random.choice(rows, size=int(rows*0.05), replace=False)] = np.nan

    df = pd.DataFrame({
        'TradeID': ids,
        'Sector': sectors,
        'Price': prices,
        'Quantity': np.random.randint(1, 1000, size=rows)
    })
    
    # 4. Duplicate some rows intentionally to test our cleaner
    df = pd.concat([df, df.sample(frac=0.1)]) # Add 10% duplicates
    
    df.to_csv(filename, index=False)
    print(f"Done! Saved {len(df)} rows to {filename}")

if __name__ == "__main__":
    generate_messy_csv()