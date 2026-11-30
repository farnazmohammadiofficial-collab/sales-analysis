# Sales Data Analysis Project

## Project Overview
This project analyzes a sample sales dataset using Python, Pandas, NumPy, and Matplotlib.

The main goal is to clean raw sales data, evaluate data quality, analyze revenue, and identify useful business insights.

## Project Objectives
- Inspect and understand raw sales data
- Detect and remove duplicate records
- Handle missing values
- Identify invalid prices and quantities
- Analyze revenue by product, category, and city
- Visualize sales performance
- Generate a data quality report

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib

## Project Structure
```text
Sales_analysis/
├── data/
│   ├── raw_sales.csv
│   └── cleaned_sales.csv
├── reports/
│   └── data_quality_report.csv
├── visualizations/
│   ├── product_revenue.png
│   ├── category_revenue.png
│   └── city_revenue.png
├── src/
│   └── sales_analysis.py
├── requirements.txt
└── README.md
```

## Data Cleaning
The dataset was inspected and cleaned through the following steps:
- Removed exact duplicate records
- Replaced missing product and city values
- Standardized city names
- Identified invalid prices and quantities
- Created a final dataset for analysis

## Analysis
The project includes:
- Revenue analysis by product
- Revenue analysis by category
- Revenue analysis by city
- Product revenue ranking
- Revenue percentage by category and city

## Key Findings
- Laptop generated the highest revenue among the products.
- Electronics accounted for the largest share of total revenue.
- Tehran generated the highest revenue among the cities.
- Sales quantity and revenue do not necessarily follow the same pattern.

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Run the analysis:

```bash
python src/sales_analysis.py
```

## Note
This project uses a small sample dataset created for educational and portfolio purposes. Its findings should not be treated as conclusions about a real business.