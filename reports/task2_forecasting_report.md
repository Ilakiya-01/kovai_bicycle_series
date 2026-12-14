# Task 2: Daily Bicycle Traffic Forecasting

## Objective and data handling

The target is the daily sum of the **`Total`** counter only. The requested forecast covers **1–7 December 2026**. Training stops at **30 November 2026**. Although the requested dates are now in the past, no observations after the cutoff were used and no December actual values are reported.

The daily table accepts 24 valid hourly readings on normal days. Four blank 02:00 readings occur on dates matching Seattle's spring-forward transitions; these are treated as **likely DST clock-gap placeholders**, and the corresponding daily totals use 23 valid readings. This is an assumption because the CSV and [City of Seattle metadata](https://data.seattle.gov/api/views/65db-xm6k.json) do not specify a timezone. The 11 consecutive missing readings from 00:00–10:00 on 18 April 2023 remain missing, and that day's daily total is excluded from training. No missing counts were imputed. West and East sidewalk counts are not model features.

## Models and features

The Seasonal Naive baseline predicts each day using the observed count from the **same weekday in the previous week**. The three machine-learning models all use the same five inputs: previous-day, previous-week, and two-weeks-prior counts (`Lag_1`, `Lag_7`, `Lag_14`), plus weekday and month.

- **Linear Regression** estimates a straight-line relationship between those inputs and the daily count.
- **Random Forest Regressor** averages predictions from many decision trees. It used 200 trees and a fixed random seed.
- **XGBoost Regressor** builds trees in sequence to reduce earlier prediction errors. It used 100 trees, depth 3, learning rate 0.05, and a fixed random seed.

These settings were fixed in advance for a manageable comparison; extensive hyperparameter tuning was not performed. The seven-day forecast is recursive: each prediction can become a lag input for a later forecast day. Predicted counts are rounded to whole numbers and constrained to be non-negative.

## Validation and results

Validation uses the first seven days of each month from **January through November 2026**. For each of the **11 chronological windows**, each model is trained only on data before the test week. Every method was evaluated on the same **77 validation days**. Machine-learning models were tested using 365-, 730-, and 1,095-day training windows. Lags use only previous calendar dates, and validation predictions are made recursively without using actual values from the validation week as inputs.

MAE is the average absolute error in crossings per day; RMSE penalizes larger errors more heavily. Lower values are better. Percentage improvement is calculated relative to Seasonal Naive; a negative value would indicate worse performance than the baseline.

| Model | Training window | MAE | RMSE | MAE improvement | RMSE improvement |
|---|---:|---:|---:|---:|---:|
| Seasonal Naive | Same weekday, previous week | 763.5 | 1,043.0 | — | — |
| Linear Regression | 365 days | **631.6** | **823.5** | **17.3%** | **21.0%** |
| Linear Regression | 730 days | 635.0 | 829.3 | 16.8% | 20.5% |
| Linear Regression | 1,095 days | 633.1 | 831.2 | 17.1% | 20.3% |
| Random Forest | 365 days | 701.7 | 916.0 | 8.1% | 12.2% |
| Random Forest | 730 days | 707.0 | 906.5 | 7.4% | 13.1% |
| Random Forest | 1,095 days | 673.8 | 879.7 | 11.8% | 15.7% |
| XGBoost | 365 days | 678.9 | 881.2 | 11.1% | 15.5% |
| XGBoost | 730 days | 684.5 | 881.0 | 10.4% | 15.5% |
| XGBoost | 1,095 days | 698.2 | 880.0 | 8.6% | 15.6% |

**Linear Regression with a 365-day window was selected.** It achieved the lowest MAE and RMSE of the tested configurations and improved on Seasonal Naive by **17.3% in MAE** and **21.0% in RMSE**. The result supports keeping the simpler model for this dataset and validation design; it does not guarantee better performance on future dates.

## Requested forecasts

The selected model was refit using eligible historical data through **30 November 2026** and used to forecast the next seven dates.

| Requested date | Forecast daily crossings |
|---|---:|
| 1 December 2026 | 1,804 |
| 2 December 2026 | 1,879 |
| 3 December 2026 | 2,065 |
| 4 December 2026 | 1,828 |
| 5 December 2026 | 1,542 |
| 6 December 2026 | 994 |
| 7 December 2026 | 1,999 |

These are model predictions, not actual observations. Machine-readable results are in [`forecast_results.csv`](../outputs/forecast_results.csv), detailed model/window scores in [`model_comparison.csv`](../outputs/model_comparison.csv), and per-validation-week scores in [`validation_window_results.csv`](../outputs/validation_window_results.csv).

## Limitations

The comparison uses 11 seven-day windows, so it samples only a small number of historical periods. Selecting among multiple model/window combinations on the same validation dates can make the winning score optimistic; an additional untouched holdout period would give a stronger final estimate. The models do not use weather, holidays, or special events, and recursive forecasts can carry earlier prediction errors into later days. The source timezone is not explicitly provided, so the four DST classifications remain assumptions that should be verified with the data publisher if possible.
