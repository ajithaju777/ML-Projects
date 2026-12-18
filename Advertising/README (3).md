# Advertising Sales Prediction

A beginner-friendly machine learning project that explores the relationship between advertising budgets and product sales, then predicts sales using **Multiple Linear Regression**.

## Project Overview

The notebook uses three advertising channels as input features:

- `TV` — advertising budget spent on TV
- `Radio` — advertising budget spent on radio
- `Newspaper` — advertising budget spent on newspapers

The target variable is:

- `Sales` — product sales

The notebook follows a typical supervised machine learning workflow: data inspection, exploratory data analysis (EDA), train-test splitting, model training, prediction, and evaluation.

## Repository Structure

```text
advertising-ml-github/
├── advertising.ipynb   # Main analysis and machine learning notebook
├── Advertising.csv     # Dataset (add this file before running)
├── requirements.txt    # Python dependencies
├── .gitignore          # Files Git should ignore
└── README.md           # Project documentation
```

## Dataset

The notebook's saved outputs indicate a dataset with **200 rows and 4 columns**:

| Column | Role | Description |
|---|---|---|
| `TV` | Feature | TV advertising budget |
| `Radio` | Feature | Radio advertising budget |
| `Newspaper` | Feature | Newspaper advertising budget |
| `Sales` | Target | Product sales |

The notebook also records zero duplicate rows and zero missing values in all four columns.

**Dataset file required:** `Advertising.csv`

The original notebook referred to a CSV at a temporary Google Colab path. That CSV was not included with the uploaded notebook, so this repository includes the notebook and project files but not the dataset. Add the dataset as `Advertising.csv` in the repository's root folder. The notebook has been updated to read this relative filename.

## Project Workflow

1. Import Python libraries.
2. Load the CSV dataset with Pandas.
3. Check duplicate records, missing values, and data types.
4. Explore the data using scatter plots, regression plots, histograms, pair plots, and a correlation heatmap.
5. Separate the independent variables (`TV`, `Radio`, `Newspaper`) from the target (`Sales`).
6. Split the data into training and testing sets:
   - Training set: 80%
   - Testing set: 20%
   - `random_state=42`
7. Train a `LinearRegression` model.
8. Predict sales for the test data.
9. Compare actual and predicted values.
10. Evaluate the model using MAE, MAPE, MSE, RMSE, and R².

## Model Evaluation

The notebook's saved output reports the following evaluation results:

| Metric | Recorded value |
|---|---:|
| Mean Absolute Error (MAE) | 1.2748 |
| Mean Absolute Percentage Error (MAPE) | 0.1088 (about 10.88%) |
| Mean Squared Error (MSE) | 2.9078 |
| Root Mean Squared Error (RMSE) | 1.7052 |
| R² Score | 0.9059 |

These are the results saved in the uploaded notebook. Re-running the notebook with the matching dataset and environment should reproduce them.

## Technologies Used

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd advertising-ml-github
```

### 2. (Recommended) Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the dataset

Place the dataset file named `Advertising.csv` in the same folder as `advertising.ipynb`.

### 5. Launch Jupyter

```bash
jupyter notebook
```

Open `advertising.ipynb` and run the cells from top to bottom.

## Learning Outcomes

By working through this project, you can practise:

- Understanding features and target variables
- Performing basic data-quality checks
- Exploratory Data Analysis (EDA)
- Visualizing relationships and correlations
- Splitting data into training and testing sets
- Building a Multiple Linear Regression model
- Making predictions
- Evaluating regression models with common metrics

## Notes

- The dataset itself was not part of the uploaded files. You must add `Advertising.csv` before running the notebook.
- The recorded metrics are included for reference and come from the notebook's saved outputs.
- This is an educational project; model performance does not establish causal relationships between advertising spend and sales.
