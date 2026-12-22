# India Wildfire Intelligence

### India Wildfire Detection, Classification & Risk Analysis Using Machine Learning

## Overview

India Wildfire Intelligence is a data analysis and machine learning project that explores historical satellite-based active-fire detections across India during 2025.

The project uses NASA's Fire Information for Resource Management System (FIRMS) dataset from the VIIRS NOAA-20 satellite to examine geographical distribution, temporal patterns, and Fire Radiative Power (FRP), and applies K-Means clustering to identify regional fire-detection hotspots.

## Objectives

- Explore and analyze historical fire detection data across India.
- Clean and preprocess satellite detection records.
- Identify geographical and temporal patterns.
- Analyze Fire Radiative Power (FRP) distributions.
- Apply K-Means clustering to identify geographical hotspot regions.
- Generate static analytical plots and an interactive hotspot map.

## Dataset

- **Source:** NASA FIRMS
- **Satellite:** VIIRS NOAA-20
- **Spatial Resolution:** 375 metres
- **Geographical Coverage:** India (`latitude`: 8.08 to 34.68, `longitude`: 68.51 to 97.04)
- **Time Period:** January 1, 2025 – December 31, 2025
- **Format:** CSV

The cleaned dataset (`data/processed/india_wildfire_cleaned.csv`) contains 655,554 satellite detection records across 16 columns (15 original attributes plus a derived `month` column).

After clustering, a slim clustered dataset (`data/processed/india_wildfire_clustered.csv`) is generated with 8 columns: `latitude`, `longitude`, `acq_date`, `month`, `frp`, `confidence`, `daynight`, and `cluster`.

**Note:** Satellite active-fire detections represent thermal anomalies and are not necessarily confirmed forest fires.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Folium
- Streamlit
- Jupyter Notebook

## Project Workflow

1. **Data Collection:** Download historical active-fire detection data from NASA FIRMS.
2. **Data Exploration:** Examine dataset structure, attributes, distributions, and patterns.
3. **Data Cleaning:** Check missing values, duplicate records, date formats, and geographical coordinates.
4. **Exploratory Data Analysis:** Analyze FRP, monthly detections, confidence levels, day/night distributions, and geographical patterns.
5. **Hotspot Clustering:** Standardize coordinates with `StandardScaler`, evaluate cluster counts using the Elbow Method and Silhouette Score, and fit K-Means (`K = 5`) on geographical coordinates.
6. **Visualization & Mapping:** Export analytical charts and an interactive Folium hotspot map (`visualization/wildfire_hotspot_map.html`).

## Exploratory Data Analysis

The initial analysis revealed:

- A total of 655,554 satellite detection records.
- March recorded the highest number of detections, followed by April.
- March and April together accounted for approximately 52.43% of annual detection records.
- Detection counts were considerably lower during the June–September period.
- The FRP distribution was strongly right-skewed.
- Daytime detections accounted for approximately 69.75% of records.
- Geographical detections were unevenly distributed, with visible concentrations across central, eastern, and northeastern India.

These findings describe satellite detection records and should not be interpreted as counts of unique fire incidents.

## K-Means Hotspot Clustering

Geographical clustering was implemented in `notebooks/02_kmeans_clustering.ipynb`:

- **Preprocessing:** `latitude` and `longitude` (655,554 records, 0 missing values) were standardized using `StandardScaler`.
- **Model Selection:**
  - Elbow Method evaluated across `K = 1` to `15`.
  - Silhouette Score evaluated across `K = 2` to `10` (20,000-record sample).
  - `K = 5` achieved the highest average silhouette score (`0.4517`) with an inertia of `243,672.88`.
- **Cluster Summary:**

| Cluster | Region Name | Center (Lat, Lon) | Detections | Share (%) | Mean FRP (MW) | Median FRP (MW) | Max FRP (MW) | Day / Night (%) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | Central & Western India | 23.340, 77.087 | 149,552 | 22.81 | 5.90 | 3.72 | 403.03 | 67.5 / 32.5 |
| 1 | North & Northwest India | 29.880, 76.482 | 66,175 | 10.09 | 5.31 | 3.74 | 233.71 | 84.1 / 15.9 |
| 2 | Southern Peninsula | 16.647, 77.784 | 148,955 | 22.72 | 5.02 | 3.72 | 328.00 | 76.5 / 23.5 |
| 3 | Northeast India | 24.986, 92.941 | 64,011 | 9.76 | 18.32 | 5.83 | 906.67 | 84.3 / 15.7 |
| 4 | East-Central India | 22.560, 83.843 | 226,861 | 34.61 | 3.93 | 2.78 | 820.37 | 58.5 / 41.5 |

- **Saved Artifacts:** The fitted K-Means model (`model/kmeans_model.pkl`), coordinate scaler (`model/scaler.pkl`), and labeled cluster centers (`model/cluster_centers.csv`) are saved for downstream applications.

## Visualizations

The `visualization/` directory contains:

### Exploratory Data Analysis
- `frp_distribution.png` — FRP Distribution
- `log_frp_distribution.png` — Log-Transformed FRP Distribution
- `monthly_distribution.png` — Monthly Detection Distribution
- `monthly_average_frp.png` — Monthly Average FRP
- `geographical_distribution.png` — Geographical Distribution of Detections
- `daynight_distribution.png` — Daytime vs Nighttime Distribution
- `confidence_distribution.png` — Detection Confidence Distribution

### Clustering & Interactive Map
- `elbow_plot.png` — Elbow Method Inertia Curve (`K = 1` to `15`)
- `silhouette_plot.png` — Silhouette Score Curve (`K = 2` to `10`)
- `kmeans_clusters.png` — Spatial K-Means Clusters (`K = 5`) with Cluster Centers
- `cluster_monthly_pattern.png` — Monthly Detection Share Heatmap Within Each Cluster
- `wildfire_hotspot_map.html` — Interactive Folium Map featuring 10,000 sampled cluster-colored detections, cluster center markers, and a toggleable 50,000-point density heatmap

## Repository Structure

```text
India-Wildfire-Intelligence/
│
├── data/
│   ├── processed/
│   │   ├── india_wildfire_cleaned.csv
│   │   └── india_wildfire_clustered.csv
│   │
│   └── raw/
│       └── wildfire_dataset_nasa.csv
│
├── model/
│   ├── cluster_centers.csv
│   ├── kmeans_model.pkl
│   └── scaler.pkl
│
├── notebooks/
│   ├── 02_kmeans_clustering.ipynb
│   └── data_exploration.ipynb
│
├── src/
│   └── test.py
│
├── visualization/
│   ├── cluster_monthly_pattern.png
│   ├── confidence_distribution.png
│   ├── daynight_distribution.png
│   ├── elbow_plot.png
│   ├── frp_distribution.png
│   ├── geographical_distribution.png
│   ├── kmeans_clusters.png
│   ├── log_frp_distribution.png
│   ├── monthly_average_frp.png
│   ├── monthly_distribution.png
│   ├── silhouette_plot.png
│   └── wildfire_hotspot_map.html
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup and Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open and run `notebooks/02_kmeans_clustering.ipynb` in Jupyter Notebook or JupyterLab to reproduce clustering, model artifacts, and cluster visualizations.
3. Open `visualization/wildfire_hotspot_map.html` in any web browser to explore the interactive hotspot map.

## Limitations

- The dataset contains satellite-observed thermal anomalies, not exclusively confirmed forest fires.
- Satellite observations are intermittent and depend on observation conditions.
- Detection counts do not necessarily represent unique fire incidents.
- K-Means clustering identifies geographical groupings and does not independently predict future fires or establish fire risk.

## Future Scope

- Build a Streamlit dashboard for interactively exploring detection patterns and cluster insights.
- Extend the analysis with additional historical datasets across multiple years.
- Explore additional machine learning approaches for wildfire-related classification and risk analysis.

## Data Source

[NASA Fire Information for Resource Management System (FIRMS)](https://firms.modaps.eosdis.nasa.gov/)

---

**Project Status:** Exploratory Data Analysis, K-Means Hotspot Clustering, and Interactive Map Completed | Streamlit Dashboard Development Planned
