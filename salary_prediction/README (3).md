# Salary Prediction Using Linear Regression

## Project Overview

This project demonstrates a simple **Linear Regression** model to predict salary based on years of work experience. The workflow is implemented in a Jupyter Notebook (`salary_data.ipynb`) using Python, Pandas, Matplotlib, and Scikit-learn.

## Dataset

The notebook reads a CSV file named `Salary_Data.csv`, containing 30 observations and two columns:

| Column | Description |
|---|---|
| `YearsExperience` | Years of work experience (input feature) |
| `Salary` | Salary value (target variable) |

Place `Salary_Data.csv` in the same working directory as the notebook, or update the file path in the data-loading cell.

## Project Workflow

1. Import the required Python libraries.
2. Load the salary dataset using Pandas.
3. Check for duplicate rows and missing values.
4. Separate the independent variable (`YearsExperience`) from the target (`Salary`).
5. Split the data into training and testing sets:
   - 80% for training
   - 20% for testing
   - `random_state=42` for reproducibility
6. Create and train a `LinearRegression` model.
7. Predict salary values for the test set.
8. Plot the actual data and fitted regression line.
9. Compare actual and predicted salaries and calculate the absolute prediction error for each test observation.

## Data Checks

The notebook's recorded outputs show:

- Duplicate rows: **0**
- Missing values: **0** in both columns
- Training feature shape: **24 rows × 1 feature**

## Technologies and Libraries

- Python
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Seaborn (imported in the notebook; not used in the shown analysis)
- Scikit-learn

## Installation

Install the required packages:

```bash
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

## How to Run

1. Download or clone this project.
2. Ensure `salary_data.ipynb` and `Salary_Data.csv` are available.
3. If needed, update the CSV path in the notebook:

   ```python
   df = pd.read_csv("Salary_Data.csv")
   ```

4. Start Jupyter Notebook:

   ```bash
   jupyter notebook
   ```

5. Open `salary_data.ipynb` and run the cells in order.

## Model Output

The notebook generates a scatter plot of the observed salary data with the fitted linear regression line. It also creates a comparison table with:

- `actual_value`: observed salary from the test set
- `predicted`: salary predicted by the model
- `error`: absolute difference between actual and predicted salary

## Learning Objectives

- Understand a basic supervised machine learning workflow.
- Identify input features and a target variable.
- Split a dataset into training and testing sets.
- Train a Linear Regression model using Scikit-learn.
- Visualize a regression line.
- Compare model predictions with actual values.

## Note

This is an introductory learning project. The notebook displays prediction errors for the test samples, but it does not calculate aggregate evaluation metrics such as MAE, MSE, RMSE, or R².
