# Lung Cancer Prediction (KNN)

An educational machine-learning project that demonstrates a K-Nearest Neighbors (KNN) classifier and a small Streamlit interface. The notebook trains the model, saves the fitted classifier and scaler, and the Streamlit app accepts four input values to produce a model prediction.

> **Important:** This project is for learning and demonstration only. It is not a medical device, screening tool, or diagnosis. Do not use its predictions to make health decisions. Anyone with health concerns should consult a qualified healthcare professional.

## Project files

```text
lung-cancer-prediction/
├── lung_cancer_prediction.ipynb   # Data preparation, scaling, KNN training and evaluation
├── app.py                         # Streamlit user interface and prediction-history storage
├── knn_lung.sav                   # Trained KNN model
├── scaler_lung.sav                # Fitted StandardScaler
├── lung_image.webp                # Image displayed by the app
├── requirements.txt               # Python dependencies
├── .gitignore
└── README.md
```

The source CSV used by the notebook is not included in the uploaded files. Add the original CSV (only if its license permits redistribution) or provide its source/download instructions. Update the CSV path in the notebook before rerunning it.

## Model workflow in the notebook

1. Load the CSV into a Pandas DataFrame.
2. Remove the `Name` and `Surname` columns.
3. Use `Age`, `Smokes`, `AreaQ`, and `Alcohol` as input features (`X`).
4. Use `Result` as the target (`y`).
5. Split the data into training and test sets with an 80:20 split and `random_state=1`.
6. Fit `StandardScaler` on the training features and transform both training and test features.
7. Train `KNeighborsClassifier(n_neighbors=5)`.
8. Evaluate using a confusion matrix and accuracy score.
9. Save the fitted model to `knn_lung.sav` and the fitted scaler to `scaler_lung.sav`.

### Result recorded in the notebook

The notebook shows 20 rows in the displayed dataset. With an 80:20 split, this produces 16 training rows and only 4 test rows. The recorded test accuracy is 100% (4/4 correct), with confusion matrix:

| Actual / Predicted | 0 | 1 |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | 0 | 3 |

**This is not evidence of a reliable model.** Four test examples are far too few to estimate real-world performance, and the dataset appears very small. A larger, appropriately sourced and clinically validated dataset, stronger validation, and expert review would be needed before any meaningful medical application could be considered.

## Streamlit app

The uploaded `app.py`:

- collects age, smoking, area-quality, and alcohol values;
- loads `knn_lung.sav` and `scaler_lung.sav`;
- scales the input with the saved scaler and calls the model;
- displays a class label; and
- attempts to save the input and result to a MySQL table named `prediction_history` in a database named `lung`.

### Important setup fixes before running

1. The uploaded image is named `lung_image.webp`, but the app currently tries to open `lung_image.jpg`. Change the app to `Image.open("lung_image.webp")`, or rename/convert the image consistently.
2. The app currently connects to MySQL using a hard-coded username and password. Do not publish real credentials. Read credentials from environment variables (for example with `python-dotenv`) and use a restricted database account.
3. Create the `lung` database and the `prediction_history` table before using the history-saving feature. The table needs columns matching `age`, `smoke`, `areaq`, `alcohol`, and `result`; choose suitable numeric types and a primary key.
4. The app opens the database connection at import time. For a more robust app, manage the connection safely and close it after use (or use a context manager / Streamlit resource caching).
5. The notebook's CSV path is a temporary Google Colab path. Replace it with the actual CSV filename/path when running locally.

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run the notebook

Open `lung_cancer_prediction.ipynb` in Jupyter Notebook, JupyterLab, VS Code, or Google Colab. Place the source CSV where the notebook expects it and run cells from top to bottom. The notebook will recreate the `.sav` model and scaler files.

## Run the Streamlit app

After installing dependencies, configuring MySQL, creating the required database/table, and fixing the image filename in `app.py`, run:

```bash
streamlit run app.py
```

## Suggested next improvements

- Obtain a larger, documented dataset with a clear source and license.
- Check the target definition and feature meanings against the dataset documentation.
- Use stratified cross-validation and report precision, recall, F1-score, and a confusion matrix.
- Compare KNN with appropriate baseline classifiers.
- Keep all preprocessing fitted only on training data, preferably in a scikit-learn `Pipeline`.
- Add input validation and clear explanations of the model's limitations.
- Never present the output as a cancer diagnosis or a substitute for clinical assessment.
