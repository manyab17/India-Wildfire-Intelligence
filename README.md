# India Wildfire Intelligence

### India Wildfire Detection, Classification & Risk Analysis Using Machine Learning

## Overview

India Wildfire Intelligence is a data analysis and machine learning project that explores historical satellite-based active-fire detections across India during 2025.

The project uses NASA's Fire Information for Resource Management System (FIRMS) dataset from the VIIRS NOAA-20 satellite to examine geographical distribution, temporal patterns, and Fire Radiative Power (FRP).

The aim is to identify geographical hotspots through K-Means clustering and understand patterns in satellite-detected fire activity.

## Objectives

- Explore and analyze historical fire detection data across India.
- Clean and preprocess satellite detection records.
- Identify geographical and temporal patterns.
- Analyze Fire Radiative Power (FRP) distributions.
- Apply K-Means clustering to identify geographical hotspots.
- Visualize detection patterns and cluster distributions.

## Dataset

- **Source:** NASA FIRMS
- **Satellite:** VIIRS NOAA-20
- **Spatial Resolution:** 375 metres
- **Geographical Coverage:** India
- **Time Period:** January 1, 2025 – December 31, 2025
- **Format:** CSV

The dataset contains 655,554 satellite detection records and 15 original attributes. A derived `month` column is added during preprocessing, resulting in 16 columns.

**Note:** Satellite active-fire detections represent thermal anomalies and are not necessarily confirmed forest fires.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Folium
- Streamlit
- Jupyter Notebook

## Project Workflow

1. **Data Collection:** Download historical active-fire detection data from NASA FIRMS.
2. **Data Exploration:** Examine dataset structure, attributes, distributions, and patterns.
3. **Data Cleaning:** Check missing values, duplicate records, date formats, and geographical coordinates.
4. **Exploratory Data Analysis:** Analyze FRP, monthly detections, confidence levels, day/night distributions, and geographical patterns.
5. **Hotspot Clustering:** Apply K-Means clustering to geographical coordinates.
6. **Visualization:** Present geographical hotspots and analytical findings.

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

## Visualizations

The `visualization/` directory contains:

- FRP Distribution
- Log-Transformed FRP Distribution
- Monthly Detection Distribution
- Monthly Average FRP
- Geographical Distribution of Detections
- Daytime vs Nighttime Distribution
- Detection Confidence Distribution

## Repository Structure

```text
Wildfire_Project/
│
├── app/
│
├── data/
│   ├── processed/
│   │   └── india_wildfire_cleaned.csv
│   │
│   └── raw/
│       └── wildfire_dataset_nasa.csv
│
├── model/
│
├── notebooks/
│   └── data_exploration.ipynb
│
├── src/
│
├── visualization/
│   ├── confidence_distribution.png
│   ├── daynight_distribution.png
│   ├── frp_distribution.png
│   ├── geographical_distribution.png
│   ├── log_frp_distribution.png
│   ├── monthly_average_frp.png
│   └── monthly_distribution.png
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Limitations

- The dataset contains satellite-observed thermal anomalies, not exclusively confirmed forest fires.
- Satellite observations are intermittent and depend on observation conditions.
- Detection counts do not necessarily represent unique fire incidents.
- K-Means clustering identifies geographical groupings and does not independently predict future fires or establish fire risk.

## Future Scope

- Develop an interactive geographical hotspot visualization.
- Build a Streamlit dashboard for exploring detection patterns.
- Extend the analysis with additional historical datasets.
- Explore additional machine learning approaches for wildfire-related analysis.

## Data Source

[NASA Fire Information for Resource Management System (FIRMS)](https://firms.modaps.eosdis.nasa.gov/)

---

**Project Status:** Exploratory Data Analysis Completed | Hotspot Clustering and Dashboard Development Planned