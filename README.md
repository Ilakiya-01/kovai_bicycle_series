# Fremont Bridge Bicycle Traffic Forecasting

This beginner-friendly data science project analyzes hourly Fremont Bridge bicycle-counter records and forecasts daily `Total` crossings for 1–7 December 2026. The notebook includes data cleaning, exploratory data analysis, missing-value checks, chronological validation, and an algorithm comparison.

The requested forecast dates are before the current date. To follow the assignment, all forecasting and validation use only records through **30 November 2026**. The December values are predictions, not actual observations.

## Project structure

```text
README.md
requirements.txt
data/
  original_dataset.csv
notebooks/
  fremont_bridge_analysis.ipynb
src/
  forecasting.py
reports/
  task1_insights_report.md
  task2_forecasting_report.md
outputs/
  forecast_results.csv
  model_comparison.csv
  validation_window_results.csv
  charts/
```

The supplied, unmodified dataset is stored once at `data/original_dataset.csv`. The notebook reads it when started from either the project root or the `notebooks` folder.

### Folder contents

- `data/` — the original CSV dataset.
- `notebooks/` — the beginner-friendly notebook containing cleaning, EDA, model validation, and forecasts.
- `src/` — the recursive seven-day forecast helper used by the notebook.
- `reports/` — the EDA findings and forecasting methodology/results.
- `outputs/charts/` — eight EDA visualizations.
- `outputs/` — model comparison, validation-window scores, and the seven forecasts.

## Data preparation and modeling

- Analyze 1 January 2023 through 30 November 2026, inclusive.
- Use `Total` as the target; West and East remain reference columns only.
- Keep missing hourly counts as missing rather than replacing them with zero.
- Use 24 valid readings for a normal daily total. Four 02:00 blanks on Seattle spring-forward dates are treated as likely daylight-saving clock-gap placeholders, so those days use their 23 valid readings. This is an assumption because the CSV does not explicitly identify its timezone.
- Exclude 18 April 2023 from daily totals and model training because 11 consecutive counter readings are missing. No imputation is applied.
- Compare the same-weekday Seasonal Naive baseline with Linear Regression, Random Forest, and XGBoost. The three machine-learning models use identical past-`Total` lags and calendar features.
- Use the same 11 chronological seven-day validation windows from January to November 2026. Model candidates are tested with 365-, 730-, and 1,095-day training windows. Report MAE, RMSE, and percentage changes relative to Seasonal Naive.
- The current validation results select 365-day Linear Regression. This is a result for the specified validation design, not a guarantee of future performance.

## Requirements

Python 3.10 or later is recommended. Install the packages listed in [`requirements.txt`](requirements.txt), including pandas, NumPy, matplotlib, scikit-learn, XGBoost, Jupyter, and ipykernel.

## Run from the project root (Windows PowerShell)

Create and activate a virtual environment, then install the project dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Open the notebook in VS Code, select the `.venv` Python kernel, and choose **Run All**. Alternatively, start Jupyter from the project root:

```powershell
python -m jupyter notebook
```

Open `notebooks/fremont_bridge_analysis.ipynb` and run cells from top to bottom. The notebook saves charts under `outputs/charts/` and forecasting CSV files under `outputs/`.

The EDA charts include daily and weekly traffic, weekday/weekend and weekday averages, hourly and monthly patterns, a 28-day rolling average, and missing-hour markers. The notebook also prints and checks the row, timestamp, missing-reading, and daily-completeness counts.

## Output files

- `outputs/charts/*.png` — EDA visualizations.
- `outputs/model_comparison.csv` — MAE, RMSE, training window, and percentage improvement over Seasonal Naive for each model/window combination.
- `outputs/validation_window_results.csv` — per-week scores for the baseline and all model/window candidates.
- `outputs/forecast_results.csv` — seven predicted daily counts for 1–7 December 2026.
- `reports/task1_insights_report.md` — EDA findings and data-quality decisions.
- `reports/task2_forecasting_report.md` — model comparison, validation method, forecast values, and limitations.

The helper in `src/forecasting.py` generates recursive seven-day predictions for any compatible estimator. Run the notebook, rather than the helper file by itself, to reproduce the cleaning, validation, charts, and output CSVs.
