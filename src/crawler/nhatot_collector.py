import requests
import json
import time
import psycopg2
from psycopg2.extras import execute_values
from datetime import datetime

class NhaTotCollector:
    def __init__(self, db_config):
        self.db_config = db_config
        self.api_url = "https://gateway.chotot.com/v1/public/ad-listing"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "application/json",
            "Origin": "https://www.nhatot.com",
            "Referer": "https://www.nhatot.com/mua-ban-bat-dong-san-tp-ho-chi-minh"
        }

    def fetch_page(self, page=0, limit=50):
        params = {
            "region_v2": 13000, # TP.HCM
            "cg": 1000,        # Bất động sản
            "limit": limit,
            "o": page * limit,
            "st": "s,k"
        }
        try:
            response = requests.get(self.api_url, params=params, headers=self.headers, timeout=15)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error fetching page {page}: {e}")
            return None

    def parse_ad(self, ad):
        try:
            # Extract basic info
            listing_id = str(ad.get("list_id"))
            title = ad.get("subject")
            price = ad.get("price")
            area = ad.get("size") or ad.get("area") # Chotot uses 'size' or 'area'
            
            # Location
            district = ad.get("area_name")
            ward = ad.get("ward_name")
            street = ad.get("street_name")
            address = f"{street}, {ward}, {district}" if street and ward and district else ad.get("address")
            
            # Details
            rooms = ad.get("rooms")
            toilets = ad.get("toilets")
            prop_type = ad.get("category_name")
            description = ad.get("body")
            
            # Geolocation
            lat = ad.get("latitude")
            lon = ad.get("longitude")
            
            # Timestamp
            posted_at = datetime.fromtimestamp(ad.get("list_time") / 1000.0) if ad.get("list_time") else None
            
            url = f"https://www.nhatot.com/mua-ban-bat-dong-san-tp-ho-chi-minh/{listing_id}.htm"

            return (
                listing_id, title, price, area, 
                (price / area) if price and area and area > 0 else None,
                district, ward, street, rooms, toilets,
                prop_type, address, description, lat, lon,
                posted_at, url, json.dumps(ad)
            )
        except Exception as e:
            print(f"Error parsing ad {ad.get('list_id')}: {e}")
            return None

    def save_to_db(self, ads_data):
        if not ads_data:
            return
        
        conn = None
        try:
            conn = psycopg2.connect(**self.db_config)
            cur = conn.cursor()
            
            query = """
            INSERT INTO real_estate_listings (
                listing_id, title, price, area, price_per_m2,
                district, ward, street, rooms, toilets,
                property_type, address, description, latitude, longitude,
                posted_at, url, raw_json
            ) VALUES %s
            ON CONFLICT (listing_id) DO UPDATE SET
                price = EXCLUDED.price,
                posted_at = EXCLUDED.posted_at,
                raw_json = EXCLUDED.raw_json;
            """
            
            execute_values(cur, query, ads_data)
            conn.commit()
            print(f"Saved/Updated {len(ads_data)} records to database.")
            
        except Exception as e:
            print(f"Database error: {e}")
            if conn: conn.rollback()
        finally:
            if conn: conn.close()

    def run(self, max_pages=5):
        for page in range(max_pages):
            print(f"Crawling page {page}...")
            data = self.fetch_page(page)
            if not data or "ads" not in data:
                break
            
            ads_list = data["ads"]
            parsed_ads = [self.parse_ad(ad) for ad in ads_list]
            parsed_ads = [ad for ad in parsed_ads if ad is not None]
            
            self.save_to_db(parsed_ads)
            
            # Be nice to the API
            time.sleep(2)

if __name__ == "__main__":
    DB_CONFIG = {
        "host": "localhost",
        "database": "real_estate_db",
        "user": "postgres",
        "password": "password123",
        "port": 5433
    }
    
    collector = NhaTotCollector(DB_CONFIG)
    collector.run(max_pages=100) # Updated to 100 pages for a larger dataset
