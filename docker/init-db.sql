CREATE TABLE IF NOT EXISTS real_estate_listings (
    id SERIAL PRIMARY KEY,
    listing_id VARCHAR(50) UNIQUE NOT NULL,
    title TEXT,
    price BIGINT,
    area DOUBLE PRECISION,
    price_per_m2 DOUBLE PRECISION,
    district TEXT,
    ward TEXT,
    street TEXT,
    rooms INTEGER,
    toilets INTEGER,
    property_type TEXT,
    address TEXT,
    description TEXT,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    posted_at TIMESTAMP,
    url TEXT,
    raw_json JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_listing_id ON real_estate_listings(listing_id);
CREATE INDEX idx_district ON real_estate_listings(district);
CREATE INDEX idx_property_type ON real_estate_listings(property_type);
