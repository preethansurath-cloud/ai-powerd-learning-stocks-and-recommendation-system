# Random Forest training report

## Trained model

- **Source data:** the project SQLite price history imported from the historical 2017 dataset.
- **Model:** custom Random Forest regressor with 100 trees per ticker.
- **Input:** the previous five daily returns predict the next daily return.
- **Training:** one fitted model for each of 31 stocks, trained on all available history.
- **Saved artifact:** `backend/data/random_forest_models.pkl`.

## Chronological holdout evaluation

The service held out the final 20% of each ticker's return windows before fitting the saved models on all available history.

| Metric | Random Forest | Mean-return baseline |
|---|---:|---:|
| Mean absolute error | 0.008181 | 0.007498 |
| Direction accuracy | 49.37% | — |
| Holdout windows | 1,519 | — |

The Random Forest's holdout error was higher than the simple baseline, and direction accuracy was close to chance. The model is available for educational experiments; it is not a dependable stock forecast or financial advice.
