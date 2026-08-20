# GreenHell Analytics

GreenHell Analytics is a Nürburgring motorsport performance dashboard that turns race-result data into structured, interactive analysis.

Built as one of my first summer motorsport projects, the goal was to move beyond a finishing-order table and explore what race data can reveal about pace, class performance, manufacturer performance, and consistency.

## What It Does

The current dashboard supports:

- Fastest-car analysis based on lap time
- Lap-time distribution by racing class
- Average speed comparison by manufacturer
- Manufacturer participation analysis
- Class-level performance summaries
- Interactive filtering by class and manufacturer
- Key metrics for cars, classes, manufacturers, and average lap time
- Full structured race-data exploration

## Data Pipeline

```text
Race Results
    ↓
Data Extraction
    ↓
Cleaning + Transformation
    ↓
Feature Engineering
    ↓
Structured Dataset
    ↓
Performance Analysis
    ↓
Interactive Dashboard
```

The project includes scripts for extracting race-result data, cleaning and transforming records, engineering additional performance fields, and preparing the final dataset used by the Streamlit application.

## Tech Stack

- Python — core processing and analysis
- Pandas — data cleaning, transformation, and aggregation
- Streamlit — interactive dashboard application
- Plotly — performance visualizations
- SQLite / SQL — structured local data storage and querying
- pdfplumber — race-result PDF extraction
- Git / GitHub — version control and documentation

## Dashboard Analysis

### Fastest Cars
Ranks the fastest entries using lap-time data and provides supporting information such as class, car number, best time, and average speed.

### Class Pace Distribution
Uses lap-time distributions to compare performance across racing classes.

### Manufacturer Performance
Aggregates average speed by manufacturer to make broader performance patterns easier to compare.

### Manufacturer Participation
Shows how the field is distributed across manufacturers.

### Class Performance Summary
Calculates class-level metrics including:

- Number of cars
- Average lap time
- Fastest lap
- Average speed

## What I Learned

GreenHell was an early project in my motorsport engineering portfolio, and its biggest lesson was that visualization is only as reliable as the data pipeline underneath it.

The project strengthened my understanding of:

- Working with imperfect real-world motorsport data
- Parsing and transforming race-result formats
- Converting race-time values into analysis-ready features
- Designing metrics that answer useful performance questions
- Separating data processing from visualization
- Building interactive analytics tools for technical exploration

## Current Scope

GreenHell Analytics is currently a descriptive motorsport analytics project. It does not currently use a machine-learning or artificial-intelligence model, so no predictive accuracy metric is reported.

Future iterations can extend the project toward predictive performance modeling, stronger event detection, automated validation, and AI-assisted race intelligence.

## Project Structure

```text
GreenHellAnalytics/
├── app.py
├── data/
├── scripts/
│   ├── clean_data.py
│   ├── database_setup.py
│   ├── extract_pdf.py
│   └── feature_engineering.py
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/ProjectsofSadia/GreenHellAnalytics.git
cd GreenHellAnalytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## Author

Sadia Anowar

- GitHub: https://github.com/ProjectsofSadia
- LinkedIn: https://www.linkedin.com/in/asadia/
