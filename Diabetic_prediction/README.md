# Diabetes Prediction Using K-Nearest Neighbors (KNN)

## Overview

This project explores a machine learning approach to predict the presence of diabetes using the **K-Nearest Neighbors (KNN)** classification algorithm.

The work is documented in the Jupyter Notebook [`diabetics_prediction.ipynb`](diabetics_prediction.ipynb). It includes initial data exploration, visualization, preprocessing, model training, and evaluation.

## Dataset

The notebook uses a dataset loaded from a file named `diabetes.csv`.

- **Rows:** 768
- **Columns:** 9 (8 input features and 1 target column)

### Features

| Column | Description |
|---|---|
| `Pregnancies` | Number of times pregnant |
| `Glucose` | Glucose measurement |
| `BloodPressure` | Blood pressure measurement |
| `SkinThickness` | Skin thickness measurement |
| `Insulin` | Insulin measurement |
| `BMI` | Body mass index |
| `DiabetesPedigreeFunction` | Diabetes pedigree function value |
| `Age` | Age |
| `Outcome` | Target variable: 0 or 1 |

The `Outcome` column is used as the prediction target. The notebook does not include the dataset file, so add `diabetes.csv` to the project before running it.

## Project Workflow

1. **Load the data** using Pandas.
2. **Explore the dataset** with descriptive statistics, column inspection, unique values, and value counts.
3. **Check missing values** using `isna().sum()`.
4. **Visualize the data** using box plots and a correlation heatmap.
5. **Separate features and target**:
   - `X`: all columns except `Outcome`
   - `y`: the `Outcome` column
6. **Split the data** into training and testing sets using a 70:30 split and `random_state=1`.
7. **Scale the features** using `StandardScaler`.
8. **Train the KNN classifier** with `n_neighbors=7`.
9. **Predict and evaluate** using a confusion matrix, accuracy score, and classification report.

## Model and Results

The notebook trains a `KNeighborsClassifier` with **7 neighbors**.

| Evaluation | Result |
|---|---:|
| Test set size | 231 records |
| Accuracy | **79.65%** |

### Classification report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| 0 | 0.80 | 0.91 | 0.85 | 146 |
| 1 | 0.80 | 0.60 | 0.68 | 85 |
| **Overall accuracy** | | | **0.80** | **231** |

### Confusion matrix

The notebook reports the following confusion matrix (rows are actual classes and columns are predicted classes):

|  | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 133 | 13 |
| Actual 1 | 34 | 51 |

These are the results recorded in the notebook for its current train/test split. They are not a guarantee of performance on new data.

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

4. Place `diabetes.csv` in the project directory.
5. Open the notebook:

   ```bash
   jupyter notebook diabetics_prediction.ipynb
   ```

6. If running outside Google Colab, update the CSV loading line in the notebook from:

   ```python
   df = pd.read_csv("/content/diabetes.csv")
   ```

   to:

   ```python
   df = pd.read_csv("diabetes.csv")
   ```

7. Run the notebook cells in order.

## Repository Structure

```text
.
├── diabetics_prediction.ipynb
├── diabetes.csv                 # Add the dataset file
└── README.md
```

## Notes and Limitations

- The notebook checks for null values, but a zero in a medical measurement column is not automatically treated as a missing value. Review the dataset and decide how such values should be handled before using the model.
- The model uses a single train/test split and the default KNN distance settings apart from `n_neighbors=7`. Further work could compare different values of `k`, use cross-validation, and evaluate additional metrics.
- This is an educational machine learning project, **not a medical diagnostic tool**. Predictions should not be used to make healthcare decisions.

## Future Improvements

- Investigate and handle invalid or missing measurement values.
- Tune the number of neighbors using cross-validation.
- Compare KNN with other classification algorithms.
- Add further evaluation visualizations and validation.

---

If you find this project useful, feel free to ⭐ the repository.
