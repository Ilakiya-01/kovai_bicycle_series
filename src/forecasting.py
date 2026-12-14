"""Simple daily forecasting helpers for the Fremont Bridge notebook."""

import pandas as pd


def forecast_seven_days(daily_totals, forecast_start, model):
    """Forecast seven days in order, using earlier predictions as later lags."""
    history = daily_totals.copy()
    forecast_start = pd.Timestamp(forecast_start)
    forecast_dates = []
    forecast_values = []

    for day_number in range(7):
        forecast_date = forecast_start + pd.Timedelta(days=day_number)

        lag_1_date = forecast_date - pd.Timedelta(days=1)
        lag_7_date = forecast_date - pd.Timedelta(days=7)
        lag_14_date = forecast_date - pd.Timedelta(days=14)

        lag_1 = history.loc[lag_1_date]
        lag_7 = history.loc[lag_7_date]
        lag_14 = history.loc[lag_14_date]

        # A missing lag means the model does not have the history it needs.
        if pd.isna(lag_1) or pd.isna(lag_7) or pd.isna(lag_14):
            raise ValueError("A required past daily Total reading is missing.")

        # Build one row of input features for this forecast date.
        new_day = pd.DataFrame(
            {
                "Lag_1": [lag_1],
                "Lag_7": [lag_7],
                "Lag_14": [lag_14],
                "DayOfWeek": [forecast_date.day_of_week],
                "Month": [forecast_date.month],
            }
        )

        predicted_value = model.predict(new_day)[0]
        predicted_value = int(round(float(predicted_value)))

        # Bicycle counts cannot be negative.
        if predicted_value < 0:
            predicted_value = 0

        forecast_dates.append(forecast_date)
        forecast_values.append(predicted_value)

        # Save this prediction so the next forecast day can use it as a lag.
        history.loc[forecast_date] = predicted_value

    forecast = pd.Series(forecast_values, index=forecast_dates, name="Forecast")
    forecast.index.name = "Date"
    return forecast
