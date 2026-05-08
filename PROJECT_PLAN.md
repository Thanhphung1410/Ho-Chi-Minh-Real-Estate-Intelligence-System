# 🗺️ Ho Chi Minh Real Estate Intelligence System - Project Roadmap

This file tracks the progress of the project. You can update the checkboxes as we complete each task.

## 🟢 Phase 1: Infrastructure & Data Acquisition
- [x] **Project Structure**: Initialize folders and environment.
- [x] **Database Design**: PostgreSQL schema for real estate data.
- [x] **Docker Setup**: `docker-compose.yml` for DB and pgAdmin.
- [x] **API Discovery**: Reverse engineer Nha Tot internal API.
- [x] **Core Crawler**: Implement `NhaTotCollector` with pagination and DB sync.
- [x] **Data Volume**: Collect at least 5,000 - 10,000 listings for HCMC.
- [ ] **Proxy/Rotator**: (Optional) Implement to avoid IP bans if volume increases.

## 🟡 Phase 2: Data Engineering & Cleaning
- [x] **Missing Value Handling**: Impute or drop nulls in key fields (rooms, toilets).
- [x] **Outlier Removal**: Filter extreme prices (e.g., <100M or >500B) and unrealistic areas.
- [x] **Standardization**: Normalize District and Ward names to a standard list.
- [x] **Feature Construction**: Calculate `price_per_m2` and extract features from `description`.

## 🔵 Phase 3: Exploratory Data Analysis (EDA)
- [ ] **Price Distribution**: Visualize price spreads across HCMC.
- [ ] **Heatmaps**: Map house prices by district using Plotly.
- [ ] **Correlation**: Analyze relationship between area, rooms, and price.

## 🔴 Phase 4: Machine Learning
- [ ] **Preprocessing**: Label Encoding for districts, Scaling for numerical data.
- [ ] **Baseline Model**: Linear Regression.
- [ ] **Advanced Model**: XGBoost / Random Forest Regressor.
- [ ] **Evaluation**: Calculate RMSE, MAE, and R² scores.

## 🟣 Phase 5: API & Dashboard
- [ ] **FastAPI Backend**: Create `/predict` and `/stats` endpoints.
- [ ] **Streamlit UI**: Build interactive dashboard for end users.
- [ ] **Map Integration**: Show listings on an interactive map.

## 🟠 Phase 6: Orchestration & Deployment
- [ ] **Airflow Pipeline**: Automate weekly crawling and model re-training.
- [ ] **Production Docker**: Final multi-container setup.
- [ ] **Documentation**: Finalize README and project report.

---
*Last updated: 2026-05-08*
