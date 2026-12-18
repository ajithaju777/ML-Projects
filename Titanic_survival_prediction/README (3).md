# Titanic Survival Prediction

A beginner-friendly machine learning project that predicts whether a passenger survived the Titanic disaster using passenger information and a K-Nearest Neighbors (KNN) classifier.

## Project Overview

The goal of this project is to build a binary classification model:

- `0` — Did not survive
- `1` — Survived

The notebook covers data inspection, cleaning, exploratory data analysis (EDA), preprocessing, model training, and evaluation.

## Dataset

The notebook expects a CSV file named `Titanic-Dataset.csv`.

The original dataset contains 891 passenger records and 12 columns. During preprocessing, rows with missing values in the remaining selected columns are removed, leaving **714 records** for analysis and modelling.

Place the CSV file in the project folder before running the notebook. If you obtained the dataset from an online source, include its original source link here:

- Dataset source: **Add your dataset URL**

## Workflow

1. **Load and inspect the data** using Pandas.
2. **Check missing values** and explore unique values.
3. **Clean the data**:
   - Drop `PassengerId`, `Name`, and `Cabin`.
   - Fill missing `Embarked` values with the mode.
   - Remove rows that still contain missing values.
   - Drop `Ticket` and `Fare`.
4. **Explore the data** using Seaborn visualizations:
   - Survival counts
   - Survival by sex
   - Survival by passenger class
   - Age distribution by survival
   - Survival by embarkation port
   - Correlation heatmap
5. **Encode categorical columns** (`Sex` and `Embarked`) as numeric values.
6. **Separate features and target**:
   - Features: `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Embarked`
   - Target: `Survived`
7. **Split the data** into training and testing sets (80% / 20%).
8. **Scale the features** with `StandardScaler`.
9. **Train a KNN classifier** with `n_neighbors=5`.
10. **Evaluate** the predictions using a confusion matrix and accuracy score.

## Model and Results

| Item | Value |
|---|---|
| Algorithm | K-Nearest Neighbors (KNN) |
| Number of neighbors (`k`) | 5 |
| Training/testing split | 80% / 20% |
| Random state | 42 |
| Test records | 143 |
| Accuracy | **80.42%** |

The confusion matrix from the notebook is:

| Actual / Predicted | Did not survive (0) | Survived (1) |
|---|---:|---:|
| Did not survive (0) | 73 | 14 |
| Survived (1) | 14 | 42 |

*The reported result is from this notebook's particular preprocessing and train-test split. It is not a guarantee of performance on other data.*

## Tools and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook / Google Colab

## How to Run

### Option 1: Google Colab

1. Upload `titanic_survival_prediction.ipynb` to Google Colab.
2. Upload `Titanic-Dataset.csv` to the Colab session.
3. Update the CSV loading path if necessary. The current notebook uses `/content/Titanic-Dataset.csv`.
4. Run the notebook cells from top to bottom.

### Option 2: Run locally

1. Clone this repository:
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Put `Titanic-Dataset.csv` in the project folder.
4. Open `titanic_survival_prediction.ipynb` in Jupyter Notebook or VS Code.
5. If needed, change the CSV path in the first cell to:
   ```python
   df = pd.read_csv("Titanic-Dataset.csv")
   ```

## Repository Structure

```text
titanic-survival-prediction/
│
├── titanic_survival_prediction.ipynb
├── Titanic-Dataset.csv          # Add this if redistribution is permitted
├── README.md
├── requirements.txt
└── .gitignore
```

## Possible Improvements

- Use imputation instead of dropping every row with a missing age.
- Use one-hot encoding for nominal categorical features such as `Embarked`.
- Compare KNN with Logistic Regression, Decision Tree, and Random Forest.
- Evaluate using precision, recall, F1-score, and cross-validation in addition to accuracy.
- Tune the value of `k` and compare model performance.

## Note

This is a learning project created to practise the machine learning workflow. The notebook demonstrates one KNN implementation; the improvement ideas above are not yet implemented.
