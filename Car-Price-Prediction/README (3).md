# Car Price Prediction

A machine learning project that predicts the selling price of a used car from its specifications and ownership details. The project uses **Python, Pandas, NumPy, Matplotlib, Seaborn, and Scikit-learn**, with a **Linear Regression** model.

## Project Overview

Used-car prices depend on several factors, such as the car's age, distance driven, fuel type, transmission, engine capacity, power, mileage, number of seats, location, owner history, and brand. This project explores these features and builds a regression model to estimate car prices.

## Dataset

The notebook reads two CSV files:

- `train-data.csv` — used for the main analysis and model training.
- `test-data (1).csv` — loaded and explored/preprocessed in the notebook.

The training data contains **6,019 rows**. The target column is `Price`. The notebook does not state the dataset's original download URL or license, so add the verified dataset source link here before publishing:

- **Dataset source:** [Add the original dataset URL]
- **Target:** `Price` (the dataset's price unit should be confirmed from its source)

> Do not upload a dataset publicly unless its license and sharing terms allow redistribution. If redistribution is not allowed, add the source link and instructions for obtaining it instead.

## Work Completed

1. Imported and inspected the data, including column names, data types, missing values, and duplicate records.
2. Explored categorical features such as location, fuel type, transmission, owner type, and car brand.
3. Extracted the brand from the car's `Name` field.
4. Converted mileage, engine capacity, and power values from text to numeric values.
5. Handled missing values in mileage, engine, power, and seats using the mode.
6. Encoded categorical features using one-hot encoding (`pandas.get_dummies`).
7. Separated the features (`X`) from the target (`y`).
8. Split the available training data into training and validation subsets.
9. Trained a Linear Regression model and evaluated its predictions.

## Features Used

The processed feature set includes:

- Year
- Kilometers driven
- Mileage
- Engine capacity
- Power
- Number of seats
- Encoded location
- Encoded fuel type
- Encoded transmission
- Encoded owner type
- Encoded car brand

The target variable is `Price`.

## Model and Evaluation

**Algorithm:** Linear Regression

The notebook uses an 80/20 train-test split with `random_state=42` and reports these evaluation results:

| Metric | Result |
|---|---:|
| MAE | 3.1540 |
| MSE | 53.3160 |
| RMSE | 7.3018 |
| R² score | 0.5667 |

The R² score indicates that the model explains approximately **56.7% of the variation** in the held-out data used in this notebook. These are the results recorded in the current notebook; they are not a guarantee of performance on new data. The error metrics are expressed in the target's price unit (confirm that unit from the dataset source).

## Repository Structure

A simple repository layout:

```text
car-price-prediction/
├── Car_price_prediction.ipynb
├── README.md
├── requirements.txt
└── data/
    ├── train-data.csv
    └── test-data (1).csv
```

If you do not have permission to publish the CSV files, leave them out and explain in the Dataset section how to obtain them.

## How to Run

### Option 1: Google Colab

1. Upload `Car_price_prediction.ipynb` to Google Colab.
2. Upload the required CSV files to the Colab session, or update the notebook's file paths to the location where you stored them.
3. Run the notebook cells in order.

### Option 2: Run Locally

1. Clone or download this repository.
2. Create and activate a Python virtual environment (recommended).
3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Put the required CSV files in the `data/` folder.
5. Update the notebook's `pd.read_csv(...)` paths to point to those files, for example:

   ```python
   df = pd.read_csv("data/train-data.csv")
   dt = pd.read_csv("data/test-data (1).csv")
   ```

6. Open the notebook in Jupyter Notebook or VS Code and run the cells in order.

## Limitations and Future Improvements

- Compare Linear Regression with models such as Decision Tree, Random Forest, and Gradient Boosting Regressors.
- Use a preprocessing pipeline so training and validation data receive exactly the same transformations.
- Fit imputers and encoders on the training split only to avoid data leakage.
- Handle categories in the test set that were not present in the training set consistently.
- Investigate outliers and evaluate whether a log transformation of the target improves results.
- Use cross-validation and additional metrics to assess model stability.
- Add a reusable prediction function or a small interface after model evaluation is improved.

## Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook / Google Colab

## Project Status

**Completed learning project — initial Linear Regression model.** The notebook documents data exploration, preprocessing, model training, and evaluation. Further model comparison and preprocessing improvements are possible.
