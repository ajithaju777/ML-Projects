# Iris Flower Classification

## Overview

This project uses a **K-Nearest Neighbors (KNN)** machine learning classifier to predict the species of an iris flower from its sepal and petal measurements.

The analysis and model implementation are provided in the Jupyter Notebook [`iris_flower_classification.ipynb`](iris_flower_classification.ipynb).

## Dataset

The notebook loads a CSV file named `iris (1).csv`.

The input features used for classification are:

| Feature | Description |
|---|---|
| `sepal_length` | Length of the sepal |
| `sepal_width` | Width of the sepal |
| `petal_length` | Length of the petal |
| `petal_width` | Width of the petal |

The target column is `species`, which contains the iris flower species.

**Important:** The notebook expects the CSV file at `/content/iris (1).csv`, which is a Google Colab-style path. Place the dataset in the project folder and update the loading line to `pd.read_csv("iris (1).csv")` when running locally.

## Project Workflow

1. **Load the dataset** using Pandas.
2. **Explore the data** with descriptive statistics, column inspection, unique values, and value counts.
3. **Check data quality** by identifying and removing duplicate rows and checking for null values.
4. **Explore relationships and distributions** using a correlation heatmap and box plot.
5. **Separate features and target**:
   - `X`: `sepal_length`, `sepal_width`, `petal_length`, and `petal_width`
   - `y`: `species`
6. **Split the data** into training and testing sets using an 80:20 split with `random_state=42`.
7. **Standardize the features** using `StandardScaler`, fitting the scaler on the training data and transforming both training and test data.
8. **Train the KNN model** using `KNeighborsClassifier` with `n_neighbors=5`.
9. **Make predictions** on the test data.
10. **Evaluate the model** using a confusion matrix, confusion matrix visualization, and accuracy score.

## Machine Learning Model

- **Algorithm:** K-Nearest Neighbors (KNN)
- **Number of neighbors (`k`):** 5
- **Test size:** 20%
- **Random state:** 42
- **Feature scaling:** StandardScaler
- **Evaluation metrics:** Confusion matrix and accuracy

The notebook calculates and prints the model's accuracy when executed. No saved execution output was present in the notebook, so a specific accuracy value is not reported here.

## Technologies and Libraries

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn

## How to Run

1. Clone or download this repository.
2. Make sure Python is installed.
3. Install the required libraries:

   ```bash
   pip install numpy pandas matplotlib seaborn scikit-learn jupyter
   ```

4. Place the dataset file `iris (1).csv` in the same folder as the notebook.
5. In the notebook, change the CSV loading line to:

   ```python
   df = pd.read_csv("iris (1).csv")
   ```

6. Start Jupyter Notebook:

   ```bash
   jupyter notebook
   ```

7. Open `iris_flower_classification.ipynb` and run the cells in order.

## Repository Structure

```text
Iris-Flower-Classification/
├── iris_flower_classification.ipynb
├── iris (1).csv
└── README.md
```

## Notes

- Duplicate rows are removed before model training.
- The notebook checks for null values, but does not include a separate missing-value imputation step.
- The scaler is fitted using the training data only, then applied to the test data.
- This is an educational classification project. Model performance should be assessed on appropriate validation data before using a model in a real application.

## Possible Improvements

- Add a classification report with precision, recall, and F1-score.
- Compare different values of `k`.
- Use cross-validation for model selection.
- Add a clearer analysis of class distribution and feature relationships.
- Save the trained model for reuse.

---

If you find this project useful, feel free to ⭐ the repository.
