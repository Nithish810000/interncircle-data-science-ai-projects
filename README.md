# Data Science & AI Internship Portfolio

Five complete InternCircle projects by **Nithish K**.

| Project | Deliverable | Key evidence |
|---|---|---|
| 01 | [Titanic EDA](project-01-titanic-eda) | Pandas inspection, cleaning, grouping, three written findings |
| 02 | [Data Visualization](project-02-data-visualization) | Histogram, box plot, bar, scatter and correlation heatmap |
| 03 | [Sales Trend Analysis](project-03-sales-trend-analysis) | Date features, monthly growth, pivot table, Pareto view, business brief |
| 04 | [ML Classifier](project-04-ml-classifier) | Decision Tree pipeline, 77.7% holdout accuracy, confusion matrix, limitations |
| 05 | [Streamlit App](project-05-streamlit-app) | Cached joblib model, input widgets, live probability, prediction screenshot |

## Reproducibility

- Python 3.12
- Public Titanic data from the seaborn-data repository
- Project 03 uses deterministic generated educational data (seed 42), clearly labelled in the notebook and brief
- Fixed random states for model evaluation
- No private or personal customer data

## Run locally

```bash
python -m pip install -r project-05-streamlit-app/requirements.txt
streamlit run project-05-streamlit-app/app.py
```

## Repository structure

Each project folder contains its own README plus the exact evidence requested by the internship guide. HTML reports make the results readable without running a notebook.
