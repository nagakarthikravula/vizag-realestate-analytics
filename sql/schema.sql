DROP TABLE IF EXISTS raw_properties CASCADE;
DROP TABLE IF EXISTS dim_locality CASCADE;

CREATE TABLE raw_properties (
    id SERIAL PRIMARY KEY,
    locality VARCHAR(100),
    price_lakhs DECIMAL(10,2),
    area_sqft       INTEGER,
    bhk_type        VARCHAR(20),
    floor_number    VARCHAR(20),
    property_age    VARCHAR(30),
    amenities       TEXT,
    source          VARCHAR(50) DEFAULT 'magicbricks',
    listing_date    DATE,
    scraped_at      TIMESTAMP DEFAULT NOW(),
    is_processed    BOOLEAN DEFAULT FALSE
);

CREATE INDEX idx_raw_locality on raw_properties(locality);
CREATE INDEX idx_raw_listing_date ON raw_properties(listing_date);
CREATE INDEX idx_raw_bhk ON raw_properties(bhk_type);


select table_name, column_name, data_type
from information_schema.columns
where table_name = 'raw_properties'
ORDER BY ordinal_position;