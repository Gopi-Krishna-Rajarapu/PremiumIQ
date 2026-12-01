# # PremiumSense --- Life Insurance Premium Prediction

A machine-learning regression application that estimates an insurance
premium from customer and policy-related inputs. The model is served
through an interactive Streamlit interface, with preprocessing artifacts
loaded from disk so that prediction-time inputs can be transformed
before inference.

> **Project scope:** The supplied Streamlit code predicts
> `Annual_Premium_Amount`. The accompanying scope-of-work document
> describes a *health insurance* premium MVP, while the application
> heading says *Life Insurance*. Confirm the intended product
> terminology and use it consistently in the UI, repository, and
> documentation before publishing.

## Overview

PremiumSense accepts customer information such as age, region, number of
dependants, BMI category, income, medical history, insurance plan,
smoking status, gender, and employment status. It converts the selected
categories into the numeric feature representation expected by the
trained model, applies the saved scaler to the configured numeric
columns, and returns a predicted annual premium.

### Main capabilities

-   Interactive input form built with Streamlit.
-   Categorical feature mapping for the model's expected inputs.
-   Saved model and scaler loaded with Joblib.
-   Scaling of selected input features using the scaler fitted during
    model development.
-   Premium estimate displayed in the application.

## Machine-learning workflow

The supplied notebook documents the following workflow:

1.  **Data loading:** Load the premium dataset from `premiums.xlsx`.
2.  **Data inspection and cleaning:** Inspect shape, columns, data
    types, missing values, duplicates, and descriptive statistics. The
    notebook drops rows with missing values, adjusts negative dependant
    counts using absolute values, replaces ages above 100 with the
    median age, removes records with income above 100 lakhs, and
    standardizes some smoking-status labels.
3.  **Exploratory data analysis:** Uses Matplotlib and Seaborn for
    plots, including boxplots and a correlation heatmap.
4.  **Feature engineering:** Maps medical-history categories to numeric
    risk scores, ordinal-encodes income level and insurance plan,
    label-encodes region and BMI category, and creates dummy variables
    for smoking status, gender, marital status, and employment status.
5.  **Feature selection and scaling:** Drops `Income_Level` and
    `Marital_status_Unmarried` in the notebook, then applies
    `MinMaxScaler` to the listed feature columns.
6.  **Model development:** The notebook contains experiments with Linear
    Regression, XGBoost Regressor, and K-Nearest Neighbors Regressor.
7.  **Artifact export:** Saves the model to `artifact/model.joblib` and
    the scaler plus scaling-column list to `artifact/scaler.joblib`.
8.  **Inference:** The Streamlit app loads those artifacts, prepares a
    one-row pandas DataFrame, scales the selected columns, and calls
    `model.predict()`.

## Application architecture

``` mermaid
flowchart TD
    A[User] --> B[Streamlit input form]
    B --> C[Categorical-to-numeric mapping]
    C --> D[Build pandas DataFrame]
    D --> E[Load saved scaler and scale configured columns]
    E --> F[Load trained regression model]
    F --> G[Predict annual premium]
    G --> H[Display estimate in Streamlit]

    I[Training notebook and premium dataset] --> J[Data cleaning and EDA]
    J --> K[Feature engineering and scaling]
    K --> L[Train and evaluate regression models]
    L --> M[Export model.joblib and scaler.joblib]
    M --> E
    M --> F
```

## Repository structure

The following is a suggested structure based on the paths used by the
application. Adjust names if your repository differs.

``` text
PremiumSense/
│
├── app.py
├── project_st.ipynb
├── premiums.xlsx                 # source dataset; do not commit if private
├── artifact/
│   ├── model.joblib
│   └── scaler.joblib
├── requirements.txt
├── README.md
└── .gitignore
```

The Streamlit script expects the two Joblib files to be inside an
`artifact/` directory next to `app.py`.

## Requirements

-   Python 3.10 or 3.11 recommended (use the Python version compatible
    with the packages and artifacts in your environment).
-   Streamlit
-   pandas
-   Joblib
-   scikit-learn
-   XGBoost

For notebook-based development and EDA, you may also need:

-   Jupyter Notebook
-   NumPy
-   Matplotlib
-   Seaborn
-   openpyxl (for reading `.xlsx` files with pandas)

### Example `requirements.txt`

``` text
streamlit
pandas
joblib
scikit-learn
xgboost
numpy
matplotlib
seaborn
openpyxl
jupyter
```

For a reproducible deployment, pin the exact versions tested in your
environment rather than relying on unpinned latest releases. In
particular, use compatible versions of scikit-learn and XGBoost for the
saved model artifacts.

## Setup and run locally

### 1. Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd PremiumSense
```

Replace the placeholder with your actual GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Add the required artifacts

Ensure these files exist:

``` text
artifact/model.joblib
artifact/scaler.joblib
```

The application cannot make predictions without the trained model and
scaler artifacts. If they are not included in the repository, generate
them by running the model-training workflow and exporting the artifacts
to the expected paths.

### 5. Run Streamlit

``` bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) in
the terminal. Open it in your browser.

## Using the application

1.  Start the Streamlit app.
2.  Enter the customer's age.
3.  Select region, BMI category, medical history, insurance plan,
    gender, smoking status, and employment status.
4.  Enter number of dependants and income in lakhs.
5.  Select **Submit the details**.
6.  Review the estimated premium shown by the application.

The result is a model estimate, not an insurance quote or an offer of
coverage.

## Input features used by the current app

  -----------------------------------------------------------------------
  Input                               Description
  ----------------------------------- -----------------------------------
  Age                                 Customer age (18--100 in the
                                      current UI)

  Region                              Customer region

  Number Of Dependants                Number of dependants (0--5 in the
                                      current UI)

  BMI Category                        Selected BMI group

  Income_Lakhs                        Annual income expressed in lakhs

  Medical History                     Selected medical-history category
                                      mapped to a numeric score

  Insurance_Plan                      Bronze, Silver, or Gold

  Smoking Status                      No Smoking, Regular, or Occasional

  Gender                              Male or Female

  Employment Status                   Salaried, Self-Employed, or
                                      Freelancer
  -----------------------------------------------------------------------

The current UI's labels and allowed ranges are application choices. They
should be checked against the dataset, training schema, and intended
business rules.

## Important validation before publishing or deploying

The README describes the supplied code and notebook, but a few issues
should be resolved before treating the prediction output as reliable:

1.  **Check the target and project terminology.** The notebook target is
    `Annual_Premium_Amount`; the SOW calls the project a *Predictive
    Health Insurance Model*, while the app title describes life
    insurance. Confirm whether this is health or life insurance and
    update all references consistently.
2.  **Correct and verify the XGBoost training split.** The notebook
    currently shows `xgb_obj.fit(x_test, y_test)`, which trains on the
    test set. The model should be fitted on `x_train, y_train`, and
    evaluated on the held-out `x_test, y_test`. Recreate and re-export
    the model after correcting this.
3.  **Verify gender encoding.** The notebook creates `Gender_Male` using
    `pd.get_dummies(..., drop_first=True)`, where the feature is
    normally 1 for the retained `Male` category and 0 for the baseline
    category. The app currently maps `Male` to 0 and `Female` to 1 for
    `Gender_Male`. Confirm the actual training column semantics and
    correct the app mapping to match training.
4.  **Keep feature order and names identical.** The inference DataFrame
    must contain exactly the feature columns used during training, in
    the same order. Consider saving the training feature names with the
    model and reindexing inference data to that schema.
5.  **Validate all category mappings.** Region, BMI, medical-history
    scores, smoking, employment, and insurance-plan mappings must
    exactly match the transformations used during training. Do not
    assume category codes are interchangeable.
6.  **Evaluate on a genuine holdout set.** Record suitable regression
    metrics such as MAE, RMSE, and R². Do not claim a 97% accuracy or a
    premium error below 10% unless those results have been measured on
    appropriate unseen data.
7.  **Check the scaler columns.** The saved `cols_to_scale` list must
    match the input DataFrame columns exactly. The same fitted scaler
    from training must be used at inference; never fit a new scaler on a
    single customer record.
8.  **Format the output clearly.** Consider displaying a rounded
    currency value with the correct currency and period only after
    confirming the dataset's currency and whether the target is annual
    or otherwise.

The SOW mentions a target of greater than 97% model accuracy and less
than 10% prediction difference for at least 95% of predictions. These
are project objectives in the supplied SOW.

## Limitations

-   Prediction quality depends on the representativeness, quality, and
    coverage of the training data.
-   The app returns an estimate from a trained regression model; it does
    not determine policy eligibility, underwriting approval, or a final
    insurer quote.
-   The supplied materials do not establish a validated model score,
    production security controls, or a completed cloud deployment.
-   The source dataset and trained artifacts may be required to run the
    application and may not be suitable for public redistribution.

## Responsible use and data privacy

Use only data you are authorized to process. Do not commit personal,
confidential, or identifiable customer information, private datasets,
credentials, or sensitive production artifacts to a public repository.
Add such files to `.gitignore` and use an approved secure storage method
for deployment.

## Future improvements

-   Build a single reusable preprocessing pipeline so training and
    inference transformations cannot drift.
-   Add input validation, clear error handling, and formatted premium
    output.
-   Add model evaluation results and visualizations to the project
    documentation.


## Disclaimer

This project is an educational / portfolio machine-learning application.
Its output is an estimated premium for demonstration and learning
purposes only. It is not financial, insurance, underwriting, or medical
advice, and it is not an official quote from LIC or any insurer.

## Author

Add your name, GitHub profile, LinkedIn profile, and project demo URL
here.

-   **GitHub:** `<YOUR_GITHUB_PROFILE_URL>`
-   **LinkedIn:** `<YOUR_LINKEDIN_PROFILE_URL>`
-   **Live Demo:** `<YOUR_DEPLOYED_APP_URL>`
