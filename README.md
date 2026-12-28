# Machine Learning Pipeline Deployment

**Course:** CS208 – Machine Learning for Data Science  
**Student:** Trinh Mai  
**Student ID:** 250094

## Project overview

This project implements a machine learning deployment pipeline using Streamlit, PostgreSQL, Pandas, Matplotlib and a Decision Tree classifier.

## Features

- Dataset loading, validation and statistics
- PostgreSQL database management
- Duplicate detection, search and updates
- Eight data visualizations
- Single and entire dataset prediction
- Precision, recall and F1 score evaluation

## Installation

Create and activate a Python 3.10 Conda environment, then install the required libraries:

```bash
pip install -r requirements.txt
```

Install PostgreSQL and start its server. Create a local PostgreSQL user named `my_admin` with password `my_password` and CREATEDB permission, as configured for this classroom demonstration.

Run the application:

```bash
python -m streamlit run app.py
```

Upload `data-employee-recruitment.csv` from the `data-notebook` folder and insert it into the database before accessing the visualization page.

The trained model is included in the model folder.