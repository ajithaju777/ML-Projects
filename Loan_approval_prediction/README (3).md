# Loan Approval Prediction

A machine learning classification project that predicts whether a loan application is likely to be approved or rejected based on applicant and loan-related information.

## Project Objective

The objective is to predict the `Loan_Status` of an applicant:

- `Y` — Loan approved
- `N` — Loan not approved

This project explores data cleaning, exploratory data analysis (EDA), categorical encoding, class balancing with SMOTE, and classification using a Bernoulli Naive Bayes model.

## Dataset

The notebook uses a CSV file named `LoanApprovalPrediction.csv`.

- Original dataset size: **614 rows × 12 columns**
- Identifier removed: `Loan_ID`
- Target column: `Loan_Status`
- Dataset source: **Add the original dataset URL here**

The CSV file is not included in this repository by default. Download it from the source and place it in the project folder before running the notebook. Check the dataset's license and terms before redistributing it.

## Features

The notebook uses the following applicant and loan attributes:

| Feature | Description |
|---|---|
| Gender | Applicant's gender |
| Married | Marital status |
| Dependents | Number of dependents |
| Education | Education status |
| Self_Employed | Whether the applicant is self-employed |
| ApplicantIncome | Applicant's income |
| CoapplicantIncome | Co-applicant's income |
| LoanAmount | Requested loan amount |
| Loan_Amount_Term | Loan repayment term |
| Credit_History | Credit history indicator |
| Property_Area | Area classification of the property |

**Target:** `Loan_Status`

## Project Workflow

1. **Load the dataset** using Pandas.
2. **Inspect the data** with `info()`, `describe()`, column checks, unique values, and value counts.
3. **Remove the identifier** (`Loan_ID`), which is not used as a predictive feature.
4. **Handle missing values**:
   - Fill missing categorical values with the mode.
   - Convert `Dependents` from text to numeric after replacing `3+` with `4`.
   - Fill missing `LoanAmount`, `Loan_Amount_Term`, and `Credit_History` values with their modes.
5. **Explore the data** using a correlation heatmap, boxplots, a count plot, and a violin plot.
6. **Encode categorical columns** using `LabelEncoder`.
7. **Separate features and target** into `X` and `y`.
8. **Split the data** into training and testing sets (80% / 20%, `random_state=0`).
9. **Balance the training data** using SMOTE. The training target changes from 332 approved / 159 rejected to 332 / 332.
10. **Train a Bernoulli Naive Bayes classifier**.
11. **Predict loan status** on the test set and calculate accuracy.

## Model and Result

| Item | Value |
|---|---|
| Algorithm | Bernoulli Naive Bayes |
| Train-test split | 80% / 20% |
| Random state for split | 0 |
| Class balancing | SMOTE on training data |
| Test records | 123 |
| Accuracy | **76.42%** |

The accuracy is the result recorded in this notebook (`0.7642`). Other evaluation measures, such as precision, recall, F1-score, and a confusion matrix, have not yet been included.

## Libraries and Tools

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- imbalanced-learn
- Jupyter Notebook / Google Colab

## How to Run

### Google Colab

1. Upload `loan_approval.ipynb` to Google Colab.
2. Upload `LoanApprovalPrediction.csv` to the Colab session.
3. Make sure the CSV path in the first notebook cell matches the uploaded file. The current notebook uses `/content/LoanApprovalPrediction.csv`.
4. Run the notebook from top to bottom.

### Run locally

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```
2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Put `LoanApprovalPrediction.csv` in the project folder.
4. Update the first notebook cell to load the local file:
   ```python
   df = pd.read_csv("LoanApprovalPrediction.csv")
   ```
5. Open the notebook in Jupyter Notebook or VS Code and run all cells.

## Repository Structure

```text
loan-approval-prediction/
│
├── loan_approval.ipynb
├── LoanApprovalPrediction.csv   # Add if redistribution is permitted
├── README.md
├── requirements.txt
└── .gitignore
```

## Potential Improvements

- Compare Bernoulli Naive Bayes with Logistic Regression, Decision Tree, Random Forest, and other suitable classifiers.
- Add a confusion matrix, classification report, precision, recall, and F1-score.
- Evaluate the effect of SMOTE against training without oversampling.
- Use a preprocessing pipeline and fit encoders on training data only to avoid data leakage.
- Review whether BernoulliNB is appropriate for the feature types; compare it with GaussianNB or other classifiers for continuous-valued features.
- Use cross-validation and tune model settings for a more reliable evaluation.

## Project Note

This is a learning project. The README reports the workflow and accuracy present in the submitted notebook. The potential improvements above are suggestions and have not been implemented in the current notebook.
