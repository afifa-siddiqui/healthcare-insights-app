# Healthcare Insurance Insights

This project analyses the US Health Insurance dataset (`insurance.csv`, 1,338 records) to see how age, BMI, region and sex relate to premium insurance charges. The analysis is done in the Jupyter notebook `Foundations_of_Python_Homework_Labs1-6.ipynb`, which exports its results to `data/summary.json` and saves two charts to `static/generated/`. A small Flask website then presents those results as a dashboard.

## Install

From the repository folder (Python 3.9 or newer):

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python -m flask --app app run --debug
```

Open the local URL printed in the terminal. Press Ctrl+C to stop the server.

## Test

```bash
python -m unittest -v test_app.py
```

## Features

- **Dashboard (`/`)**: the number of records, metric cards with the mean, median, standard deviation and range of age, BMI, children and charges, the two charts from the notebook (Questions 4.1 and 4.2), and a table of the four correlations with charges.
- **Findings (`/findings`)**: the three evidence-based findings written in the notebook, read from `summary.json`.
- **Summary API (`/api/summary`)**: the full contents of `summary.json` as a JSON response.
- **Tests (`test_app.py`)**: automated checks that every route works and shows the expected data.
