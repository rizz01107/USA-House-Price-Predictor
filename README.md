# USA House Price Predictor

A Streamlit app that estimates a house price from five area-level features using a
trained linear-regression model (`usa_housing_model.pkl`).

## Features

Enter the following in the sidebar form and click **Predict Price**:

| Input | Description |
|---|---|
| Average Area Income ($) | Mean income of the area |
| House Age (Years) | Average age of houses in the area |
| Number of Rooms | Average number of rooms |
| Number of Bedrooms | Average number of bedrooms |
| Area Population | Population of the area |

These match the training columns used by the model:
`Avg. Area Income`, `Avg. Area House Age`, `Avg. Area Number of Rooms`,
`Avg. Area Number of Bedrooms`, and `Area Population`.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local URL Streamlit prints (usually http://localhost:8501).

## Project structure

```
app.py                  Streamlit UI and prediction logic
usa_housing_model.pkl   Trained scikit-learn linear-regression model
requirements.txt        streamlit, pandas, scikit-learn, numpy
```

## Note

Pickle files can execute arbitrary code when loaded. Only run this app with the
model file from this repository or another source you trust.

**Author:** Muhammad Rizwan — https://github.com/rizz01107
