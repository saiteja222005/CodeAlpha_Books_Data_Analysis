# CodeAlpha Books Data Analysis

This project analyzes a sample book dataset to explore pricing, ratings, and category trends.

## Project structure

- `data/books_raw.csv`: raw dataset with mixed formatting
- `data/books_cleaned.csv`: cleaned dataset ready for analysis
- `scripts/scraper.py`: data cleaning and preparation script
- `notebooks/EDA.ipynb`: exploratory data analysis notebook
- `visualizations/`: generated charts for price, rating, and category analysis

## Setup

```bash
cd CodeAlpha_Books_Data_Analysis
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run the cleaning script

```bash
python scripts/scraper.py
```

## Exploratory analysis

Open the notebook in Jupyter:

```bash
jupyter notebook notebooks/EDA.ipynb
```

## Generated insights

The project includes visualizations for:

- price distribution
- rating distribution
- category analysis

