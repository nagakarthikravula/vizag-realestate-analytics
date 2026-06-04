# Visakhapatnam Real Estate Market Intelligence System

## Problem Statement
Real estate buyers, investors, and agents in Visakhapatnam lack a 
centralized, data-driven view of property price trends across localities. 
Decisions are made based on broker opinions rather than market data.

This project builds an end-to-end analytics system that collects property 
listings from MagicBricks and 99acres, processes them through an ETL pipeline, 
stores them in PostgreSQL, and delivers insights through a Power BI dashboard.

## Key Questions This Project Answers
1. Which Vizag localities have the highest price per sq ft?
2. How do property prices vary by BHK type across areas?
3. Which localities are undervalued relative to their amenities?
4. What is the price trend over time by locality?
5. Where should a buyer look for the best value properties?

## Architecture
[MagicBricks / 99acres] → [Python Scraper] → [PostgreSQL Raw Layer]
↓
[Python Transform (pandas)]
↓
[PostgreSQL Analytics Layer]
↓
[Power BI Dashboard]


## Tech Stack
| Component      | Technology              |
|----------------|-------------------------|
| Language       | Python 3.11             |
| Data Storage   | PostgreSQL 15           |
| Transformation | Python (pandas)         |
| Visualization  | Power BI                |
| Version Control| Git + GitHub            |

## Data Sources
- **MagicBricks Visakhapatnam**: Property listings (manually collected + scraping)
- **99acres Visakhapatnam**: Cross-validation of prices
- **Google Maps API**: Locality geolocation (planned)

## Project Status
- [x] Environment setup
- [x] Database schema designed
- [x] Raw data collection started
- [ ] ETL pipeline (in progress)
- [ ] Power BI dashboard
- [ ] Final analysis

## Setup Instructions
```bash
# Clone the repository
git clone git@github.com:naga-karthik-ravula/vizag-realestate-analytics.git
cd vizag-realestate-analytics

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your PostgreSQL credentials

# Initialize database
psql -U postgres -d vizag_realestate -f sql/schema.sql

# Run pipeline
python src/pipeline.py


KPIs Being Tracked
Median price per sq ft by locality
Average price by BHK type per locality
Listing count (supply indicator) by locality
Price range spread (min to max) per area
Price per sq ft vs amenity score correlation
Author
Naga Karthik Ravula
B.Tech Data Science | Visakhapatnam, India