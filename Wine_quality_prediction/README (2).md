# Wine Quality Prediction

## Overview

This project uses a **K-Nearest Neighbors (KNN) classifier** to predict wine quality from physicochemical properties of wine. The notebook works with both red and white wine records and uses the `quality` column as the target.

The analysis, preprocessing, model training, evaluation, and model export steps are documented in [`wine_quality_prediction.ipynb`](wine_quality_prediction.ipynb).

## Dataset

The notebook loads a CSV file named `winequalityN.csv`.

The original dataset contains **6,497 records** and 13 columns. After removing duplicate rows, **5,329 records** remain in the notebook.

### Features

| Column | Description |
|---|---|
| `type` | Wine type: red or white (encoded as 0 or 1) |
| `fixed acidity` | Fixed acidity |
| `volatile acidity` | Volatile acidity |
| `citric acid` | Citric acid |
| `residual sugar` | Residual sugar |
| `chlorides` | Chloride content |
| `free sulfur dioxide` | Free sulfur dioxide |
| `total sulfur dioxide` | Total sulfur dioxide |
| `density` | Density |
| `pH` | pH value |
| `sulphates` | Sulphates |
| `alcohol` | Alcohol content |
| `quality` | Wine quality score (prediction target) |

The `quality` column is treated as a multi-class classification target.

**Dataset requirement:** The CSV file is not included in the notebook upload. Place `winequalityN.csv` in the project folder. The notebook currently reads it from `/content/winequalityN.csv` (a Google Colab path); for local use, change the line to `pd.read_csv("winequalityN.csv")`.

## Project Workflow

1. **Load the dataset** using Pandas.
2. **Explore the data** by inspecting column names, data types, unique values, value counts, and descriptive statistics.
3. **Encode wine type** by mapping `red` to `0` and `white` to `1`.
4. **Remove duplicate records** using `drop_duplicates()`.
5. **Check and handle missing values** in the numerical columns.
6. **Perform exploratory data analysis (EDA)** using a correlation heatmap and box plots.
7. **Handle selected outliers** by clipping fixed acidity, citric acid, and residual sugar values. Fixed acidity and residual sugar are handled separately for red and white wine.
8. **Separate features and target**:
   - `X`: all columns except `quality`
   - `y`: `quality`
9. **Split the data** into training and testing sets using a 70:30 split and `random_state=42`.
10. **Scale the features** using `StandardScaler`, fitted on the training data.
11. **Train the KNN classifier** with `n_neighbors=5`.
12. **Evaluate the model** using a confusion matrix and accuracy score.
13. **Export the trained model and scaler** using Joblib.

## Model and Results

| Setting | Value |
|---|---|
| Algorithm | K-Nearest Neighbors (KNN) |
| Number of neighbors (`k`) | 5 |
| Train-test split | 70:30 |
| Random state | 42 |
| Feature scaling | StandardScaler |
| Evaluation | Confusion matrix, accuracy |
| Recorded test accuracy | **51.28%** |

The accuracy above is the result recorded in the notebook for its current train/test split. It is not a guarantee of performance on unseen data.

## Saved Model Files

The notebook includes code to export these files:

- `knn_wine.pkl` — trained KNN classifier
- `scaler_wine.pkl` — fitted StandardScaler

These files are created when the corresponding notebook cells are executed. They are not included with the notebook upload; add them to the repository only if you want to distribute the trained artifacts.

## Technologies and Libraries

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

## How to Run

1. Clone or download the repository.
2. Make sure Python is installed.
3. Install the required libraries:

   ```bash
   pip install numpy pandas matplotlib seaborn scikit-learn joblib jupyter
   ```

4. Place `winequalityN.csv` in the same folder as the notebook.
5. Update the dataset path in the first notebook cell if running locally:

   ```python
   df = pd.read_csv("winequalityN.csv")
   ```

6. Start Jupyter Notebook:

   ```bash
   jupyter notebook
   ```

7. Open `wine_quality_prediction.ipynb` and run the cells in order.

## Repository Structure

```text
Wine-Quality-Prediction/
├── wine_quality_prediction.ipynb
├── winequalityN.csv
├── knn_wine.pkl          # Generated when the model export cell runs
├── scaler_wine.pkl       # Generated when the scaler export cell runs
└── README.md
```

## Notes and Possible Improvements

- Review the missing-value imputation cell before relying on the results. In the current notebook, the same mean value is used to fill several different feature columns; each column should generally be imputed using an appropriate statistic for that column.
- The target classes are imbalanced. Consider using stratified splitting and evaluating per-class precision, recall, and F1-score in addition to accuracy.
- Tune `n_neighbors` using cross-validation rather than relying on a single value of `k`.
- Compare KNN with other classification algorithms.
- Consider using a Scikit-learn pipeline to keep preprocessing and model training together and reduce the risk of inconsistent preprocessing.
- Wine quality predictions are estimates based on the dataset and should not be treated as definitive assessments of wine quality.

---

If you find this project useful, feel free to ⭐ the repository.
