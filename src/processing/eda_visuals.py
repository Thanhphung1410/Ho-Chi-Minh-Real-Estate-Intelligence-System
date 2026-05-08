import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
import os

# Set plotting style
sns.set_theme(style="whitegrid")
plt.rcParams['font.family'] = 'DejaVu Sans' # Use a standard font

class EDAVisualizer:
    def __init__(self, db_config):
        self.engine = create_engine(f"postgresql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/{db_config['database']}")
        self.output_dir = "reports/figures"
        os.makedirs(self.output_dir, exist_ok=True)

    def load_data(self):
        print("Loading cleaned data from PostgreSQL...")
        return pd.read_sql("SELECT * FROM cleaned_listings", self.engine)

    def plot_top_districts_price(self, df):
        print("Generating: Top Districts by Price...")
        plt.figure(figsize=(12, 6))
        # Group by district and calculate mean price per m2, then convert to millions
        top_districts = df.groupby('district')['price_per_m2'].mean().sort_values(ascending=False).head(15) / 1_000_000
        
        sns.barplot(x=top_districts.values, y=top_districts.index, palette="viridis")
        plt.title("Top 15 Districts by Average Price per m2 (Million VND)", fontsize=14)
        plt.xlabel("Average Price (Million VND/m2)")
        plt.ylabel("District")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/top_districts_price.png")
        plt.close()

    def plot_listing_count(self, df):
        print("Generating: Listing counts by district...")
        plt.figure(figsize=(12, 6))
        order = df['district'].value_counts().index
        sns.countplot(data=df, y='district', order=order, palette="magma")
        plt.title("Number of Listings by District", fontsize=14)
        plt.xlabel("Count")
        plt.ylabel("District")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/listing_counts.png")
        plt.close()

    def plot_property_type_pie(self, df):
        print("Generating: Property type distribution...")
        plt.figure(figsize=(8, 8))
        counts = df['property_type'].value_counts()
        plt.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
        plt.title("Property Type Distribution", fontsize=14)
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/property_type_dist.png")
        plt.close()

    def plot_alley_vs_front(self, df):
        print("Generating: Alley vs Front-street comparison...")
        # Only for houses and apartments
        subset = df[df['property_type'].isin(['Nhà ở', 'Căn hộ/Chung cư'])]
        plt.figure(figsize=(10, 6))
        
        # Create a label for better visualization
        subset['Location Type'] = 'Other'
        subset.loc[subset['is_alley'] == 1, 'Location Type'] = 'Alley House (Nhà hẻm)'
        subset.loc[subset['is_front_street'] == 1, 'Location Type'] = 'Front Street (Mặt tiền)'
        
        # Filter only identified types
        subset = subset[subset['Location Type'] != 'Other']
        
        avg_price = subset.groupby('Location Type')['price_per_m2'].mean() / 1_000_000
        sns.barplot(x=avg_price.index, y=avg_price.values, palette="coolwarm")
        plt.title("Average Price per m2: Alley vs Front Street (Million VND)", fontsize=14)
        plt.ylabel("Million VND/m2")
        plt.tight_layout()
        plt.savefig(f"{self.output_dir}/alley_vs_front.png")
        plt.close()

if __name__ == "__main__":
    DB_CONFIG = {
        "host": "localhost",
        "database": "real_estate_db",
        "user": "postgres",
        "password": "password123",
        "port": 5433
    }
    
    viz = EDAVisualizer(DB_CONFIG)
    df = viz.load_data()
    if not df.empty:
        viz.plot_top_districts_price(df)
        viz.plot_listing_count(df)
        viz.plot_property_type_pie(df)
        viz.plot_alley_vs_front(df)
        print("\nAll charts have been generated in 'reports/figures/' directory!")
    else:
        print("No cleaned data found. Please run data_cleaning.py first.")
