import requests
import json
import time

def fetch_nhatot_listings(page=0, limit=20):
    """
    Fetch listings from Nha Tot (Chợ Tốt Nhà) API.
    region_v2 = 13000 (TP.HCM)
    cg = 1000 (Bất động sản)
    """
    url = "https://gateway.chotot.com/v1/public/ad-listing"
    
    params = {
        "region_v2": 13000, # TP.HCM
        "cg": 1000,        # Bất động sản
        "limit": limit,
        "o": page * limit,
        "st": "s,k"        # sort by date
    }
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "application/json",
        "Origin": "https://www.nhatot.com",
        "Referer": "https://www.nhatot.com/mua-ban-bat-dong-san-tp-ho-chi-minh"
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

if __name__ == "__main__":
    data = fetch_nhatot_listings(page=0, limit=5)
    if data:
        print(f"Successfully fetched {len(data.get('ads', []))} ads.")
        # Save sample to data/raw
        with open("data/raw/nhatot_sample.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print("Sample data saved to data/raw/nhatot_sample.json")
    else:
        print("Failed to fetch data.")
