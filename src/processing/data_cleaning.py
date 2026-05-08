import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import numpy as np

class DataCleaner:
    def __init__(self, db_config):
        self.db_config = db_config
        # Create SQLAlchemy engine for pandas
        self.engine = create_engine(f"postgresql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}")

    def load_data(self):
        print("Loading data from PostgreSQL...")
        query = "SELECT * FROM real_estate_listings"
        return pd.read_sql(query, self.engine)

    def clean(self, df):
        print(f"Initial records: {len(df)}")
        
        # 1. Basic Cleaning
        # Drop duplicates by listing_id
        df = df.drop_duplicates(subset=['listing_id'])
        
        # Handle missing numeric values
        df['rooms'] = df['rooms'].fillna(0).astype(int)
        df['toilets'] = df['toilets'].fillna(0).astype(int)
        
        # 2. Outlier Removal (Business Logic for HCMC)
        # Price should be realistic (e.g., between 500 million and 200 billion VND)
        # We assume records outside this range are either rental, land-only, or errors
        df = df[(df['price'] >= 500_000_000) & (df['price'] <= 200_000_000_000)]
        
        # Area should be realistic (e.g., between 15m2 and 1000m2 for residential)
        df = df[(df['area'] >= 15) & (df['area'] <= 1000)]
        
        # 3. Standardization
        # Remove emojis and special icons from title and description
        import re
        def remove_emojis(text):
            if not text: return text
            # Use regex to keep Vietnamese characters, numbers, and basic punctuation
            # but remove emojis and special decorative icons
            # This pattern keeps standard alphanumeric and common Vietnamese marks
            return re.sub(r'[^\x00-\x7F\u00C0-\u1EFF\s,.\-\/\(\)\!\?\%\:\+]', '', text).strip()
        
        df['title'] = df['title'].apply(remove_emojis)
        df['description'] = df['description'].apply(remove_emojis)
        
        # Normalize district names
        df['district'] = df['district'].str.strip()
        
        # Example: Mapping Thu Duc City
        thu_duc_parts = ['Quận 2', 'Quận 9', 'Quận Thủ Đức', 'Thành phố Thủ Đức']
        df.loc[df['district'].isin(thu_duc_parts), 'district'] = 'TP. Thủ Đức'
        
        # 4. Feature Engineering (Basic)
        # Re-calculate price_per_m2 to ensure consistency
        df['price_per_m2'] = df['price'] / df['area']
        
        # Extract keywords from description (e.g., alley vs front-street)
        df['is_alley'] = df['description'].str.contains('hẻm|ngõ', case=False, na=False).astype(int)
        df['is_front_street'] = df['description'].str.contains('mặt tiền', case=False, na=False).astype(int)
        
        print(f"Records after cleaning: {len(df)}")
        return df

    def save_cleaned_data(self, df):
        import json
        # Convert dict to JSON string for PostgreSQL
        df['raw_json'] = df['raw_json'].apply(lambda x: json.dumps(x, ensure_ascii=False) if isinstance(x, dict) else x)
        
        # Save to a new table or CSV for EDA
        output_path = "data/processed/cleaned_listings.csv"
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        print(f"Cleaned data saved to {output_path}")
        
        # Also save to PostgreSQL in a new table
        df.to_sql('cleaned_listings', self.engine, if_exists='replace', index=False)
        print("Cleaned data saved to 'cleaned_listings' table in PostgreSQL.")

if __name__ == "__main__":
    DB_CONFIG = {
        "host": "localhost",
        "database": "real_estate_db",
        "user": "postgres",
        "password": "password123",
        "port": 5433
    }
    
    cleaner = DataCleaner(DB_CONFIG)
    raw_df = cleaner.load_data()
    if not raw_df.empty:
        cleaned_df = cleaner.clean(raw_df)
        cleaner.save_cleaned_data(cleaned_df)
    else:
        print("No data found to clean. Please run the crawler first.")
