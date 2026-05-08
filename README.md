# 🏙️ Ho Chi Minh Real Estate Intelligence System (HCM-REIS)

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red.svg)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-Container-blue.svg)](https://www.docker.com/)
[![Airflow](https://img.shields.io/badge/Airflow-Pipeline-orange.svg)](https://airflow.apache.org/)

An end-to-end data engineering and machine learning platform designed to crawl, process, analyze, and predict real estate prices across Ho Chi Minh City.

---

## 📌 Project Overview
HCM-REIS is a comprehensive solution for real estate market analysis. It automates the data collection process from major Vietnamese real estate portals, applies advanced cleaning and feature engineering, and uses machine learning to provide accurate price valuations.

### 🎯 Objectives
- **Automated Data Pipeline**: Scrape real-time listings using Selenium/BeautifulSoup.
- **Market Intelligence**: Provide interactive dashboards for market trends and price heatmaps.
- **Accurate Valuation**: Predict house prices based on various features (location, size, amenities).
- **Scalable Infrastructure**: Deploy via Docker with orchestrated ETL tasks using Airflow.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[Data Sources: Bất động sản, Chợ Tốt, Alonhadat] -->|Selenium/BS4| B(Crawler Module)
    B --> C{Airflow Orchestrator}
    C --> D[Raw Data: PostgreSQL]
    D --> E(Data Cleaning & ETL)
    E --> F[Processed Data: PostgreSQL]
    F --> G(EDA & Feature Engineering)
    G --> H(ML Model Training: XGBoost)
    H --> I[Model Registry/Storage]
    I --> J(FastAPI Backend)
    F --> K(Streamlit Dashboard)
    J --> K
    K --> L[End User]
```

---

## 🛠️ Tech Stack
- **Languages**: Python (Pandas, NumPy)
- **Visualization**: Plotly, Seaborn, Matplotlib
- **Crawling**: Selenium, BeautifulSoup, Requests
- **Machine Learning**: Scikit-Learn, XGBoost
- **API**: FastAPI
- **Dashboard**: Streamlit
- **Database**: PostgreSQL
- **Orchestration**: Apache Airflow
- **DevOps**: Docker, Docker Compose

---

## 📊 Data Scope & Features
| Category | Details |
|----------|---------|
| **Primary Sources** | batdongsan.com.vn, chotot.com, alonhadat.com.vn |
| **Geographic Scope** | All 22 districts of Ho Chi Minh City (including Thu Duc City) |
| **Property Types** | Apartments, Townhouses, Villas, Residential Land |
| **Key Features** | Price, Area, District, Bedrooms, Bathrooms, House Type, Address, Latitude/Longitude |

---

## 📂 Project Structure
```text
.
├── airflow/              # Airflow DAGs and configuration
├── src/
│   ├── crawler/          # Selenium & BS4 Scrapers
│   ├── processing/       # Data Cleaning & Feature Engineering
│   ├── models/           # ML Training & Evaluation scripts
│   ├── api/              # FastAPI Backend
│   └── dashboard/        # Streamlit Application
├── notebooks/            # Jupyter Notebooks for EDA
├── data/                 # Local data storage (ignored by git)
├── docker/               # Dockerfiles and Compose configs
├── requirements.txt      # Project dependencies
└── README.md
```

---

## 🚀 Getting Started
*(Coming Soon)*
1. Clone the repo
2. Setup environment variables
3. Run `docker-compose up`

---

## 📈 Roadmap
- [ ] Phase 1: Crawler development & PostgreSQL schema design
- [ ] Phase 2: Data Cleaning & Exploratory Data Analysis (EDA)
- [ ] Phase 3: Feature Engineering & ML Model selection (XGBoost)
- [ ] Phase 4: API development & Dashboard UI
- [ ] Phase 5: Airflow integration & Dockerization
