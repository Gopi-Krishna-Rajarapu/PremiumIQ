

# 🛡️ PremiumIQ

**Machine-learning powered health insurance premium estimator, built with XGBoost and Streamlit.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B.svg)](https://streamlit.io/)
[![XGBoost](https://img.shields.io/badge/Model-XGBoost-green.svg)](https://xgboost.readthedocs.io/)

[**Live Demo**]([https://YOUR-APP-NAME.streamlit.app](https://premiumiq-ml.streamlit.app/)) · [Report a Bug](../../issues) · [Request a Feature](../../issues)

![PremiumIQ demo](assets/demo.gif)

</div>

---

## Table of Contents
- [About the Project](#about-the-project)
- [Features](#features)
- [Screenshots](#screenshots)
- [Tech Stack](#tech-stack)
- [How It Works](#how-it-works)
- [Dataset](#dataset)
- [Model Performance](#model-performance)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Deployment](#deployment)
- [Retraining the Model](#retraining-the-model)
- [Limitations](#limitations)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## About the Project

Health insurance premiums depend on many factors, and customers rarely know what they will be quoted before they talk to an agent. **PremiumIQ** takes a few simple details about a person (age, region, BMI, smoking status, medical history, income, plan, and so on) and instantly returns an **estimated annual, quarterly and monthly premium in ₹**.

The project covers the full ML workflow: data cleaning, feature engineering, model comparison, model export, and an interactive web front end.

> ⚠️ **Disclaimer:** PremiumIQ is an educational project. Outputs are estimates and not an official insurance quote.

## Features

- Instant premium prediction from a simple form (annual, quarterly and monthly view)
- Built-in **BMI calculator** from height and weight that fills in the BMI category
- Input validation with sensible limits (age 18-100, 0-5 dependants, income ₹1-100 lakhs)
- Cached model loading (`st.cache_resource`) for fast responses
- Friendly error message if model files are missing
- Reproducible training notebook covering cleaning, encoding, scaling and model comparison

## Screenshots

| Input form | Prediction result |
|:---:|:---:|
| ![Form](assets/screenshot-form.png) | ![Result](assets/screenshot-result.png) |

| BMI calculator | Mobile view |
|:---:|:---:|
| ![BMI](assets/screenshot-bmi.png) | ![Mobile](assets/screenshot-mobile.png) |

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.10+ |
| Data | pandas, NumPy |
| ML | scikit-learn (preprocessing, Linear Regression, KNN), XGBoost |
| Persistence | joblib |
| Front end | Streamlit |
| Notebook | Jupyter, matplotlib, seaborn |

## How It Works

```
User form  ->  Encode categories  ->  MinMax scale  ->  XGBoost Regressor  ->  Annual premium (₹)
 (Streamlit)    (same mappings as       (saved scaler)      (saved model)          + monthly / quarterly
                 training)
```

1. The user fills in the form in `frontend.py`.
2. Categorical answers are converted to the same numeric codes used during training (ordinal, label and one-hot encodings, plus a medical-history risk score).
3. The saved `MinMaxScaler` scales the features.
4. The saved XGBoost model predicts the annual premium, which is also shown per quarter and per month.

**Medical history** is converted to a risk score (for example No Disease = 0, Thyroid = 5, Diabetes = 6, Heart disease = 8, combinations up to 14).

## Dataset

- **File:** `data/premiums.xlsx` (50,000 rows, 13 columns)
- **Target:** `Annual_Premium_Amount` (₹)
- **Features:** Age, Gender, Region, Marital status, Number of dependants, BMI category, Smoking status, Employment status, Income level, Income (lakhs), Medical history, Insurance plan

**Cleaning steps (see notebook):**
- Dropped 24 rows with missing values
- Converted negative dependant counts to positive values
- Replaced impossible ages (> 100) with the median age
- Removed 10 rows with income above 100 lakhs
- Standardised inconsistent smoking labels ("Smoking=0", "Does Not Smoke", "Not Smoking" → "No Smoking")
- Dropped `Income_Level` and `Marital_status` (highly correlated with `Income_Lakhs` and dependants)

Final modelling dataset: **49,966 rows**.

## Model Performance

R² score on the 20% hold-out test set (`random_state=42`):

| Model | R² | Notes |
|---|---|---|
| Linear Regression | 0.910 | Baseline |
| KNN Regressor (k=5) | 0.936 | |
| **XGBoost Regressor** | **TODO** | Fill in after re-evaluating (see note below) |

> **Note:** In the current notebook the XGBoost model is fitted on the *test* split (`xgb_obj.fit(x_test, y_test)`), so the 0.98 score it reports is not a valid generalisation score. Retrain on `x_train, y_train`, evaluate on `x_test`, and update this table with the real numbers (also add MAE / RMSE).

## Project Structure

```
PremiumIQ/
├── artifact/
│   ├── model.joblib                      # Trained XGBoost model
│   └── scaler.joblib                     # MinMaxScaler + list of scaled columns
├── assets/                               # Screenshots and demo GIF used in this README
├── data/
│   └── premiums.xlsx                     # Training dataset
├── notebooks/
│   └── project_train_feature_eng.ipynb   # EDA, cleaning, feature engineering, training
├── frontend.py                           # Streamlit application
├── requirements.txt                      # Python dependencies
├── Dockerfile                            # Container deployment
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites
- Python 3.10 or newer
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Gopi-Krishna-Rajarapu/Premium IQ
cd PremiumIQ

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
streamlit run frontend.py
```

Open http://localhost:8501, fill in the form, and click **Submit the details**. If you are unsure about your BMI category, open the **BMI calculator** expander, then click **Use this category**.

## Deployment

### Option 1: Streamlit Community Cloud (free, recommended)
1. Push the repo to GitHub (make sure `artifact/model.joblib` and `artifact/scaler.joblib` are committed).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, choose the repository and branch `main`, and set the main file to `frontend.py`.
4. Click **Deploy**. Add the live URL to the top of this README.

### Option 2: Docker

```bash
docker build -t premiumiq .
docker run -p 8501:8501 premiumiq
```

This image can be deployed to Render, Railway, Google Cloud Run, AWS App Runner or Azure Container Apps.

### Deployment checklist
- [ ] Folder is named `artifact/` (the app loads `artifact/model.joblib`)
- [ ] `requirements.txt` includes every import (`streamlit`, `pandas`, `joblib`, `scikit-learn`, `xgboost`)
- [ ] Library versions match those used to train the model (see below)
- [ ] App runs locally from a fresh virtual environment
- [ ] Live URL added to the README and the GitHub repo "About" section

> **Version matching matters:** joblib files are only guaranteed to load with the same `scikit-learn` and `xgboost` versions used to create them. Pin the exact versions from your training environment (`pip freeze | findstr /i "scikit xgboost pandas streamlit joblib"`).

## Retraining the Model

1. Open `notebooks/project_train_feature_eng.ipynb`.
2. Make sure the data path points to `../data/premiums.xlsx` and the export path to `../artifact/`.
3. Run all cells. The notebook writes `model.joblib` and `scaler.joblib` to `artifact/`.
4. Keep the category-to-number mappings in `frontend.py` identical to the training encodings.

## Limitations

- Trained on a single (likely synthetic) dataset, so predictions should not be used for real pricing.
- Only 12 input features; real insurers use many more factors.
- Medical history uses a fixed risk-score mapping, not clinical data.
- Hyper-parameters were not tuned (XGBoost uses `n_estimators=10`).

## Roadmap

- [ ] Fix train/test split for XGBoost and publish honest metrics (MAE, RMSE, R²)
- [ ] Hyper-parameter tuning with cross-validation
- [ ] scikit-learn `Pipeline` so encoding, scaling and model ship as one artifact
- [ ] Feature importance / SHAP explanation of each prediction
- [ ] Compare premiums across Bronze / Silver / Gold plans
- [ ] Unit tests for encoding logic and the BMI function
- [ ] CI with GitHub Actions

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

## License

Distributed under the MIT License.

## Author

**Gopi Krishna Rajarapu**
- GitHub: [Gopi-Krishna-Rajarapu](https://github.com/Gopi-Krishna-Rajarapu)
- LinkedIn: [Gopi Krishna Rajarapu](https://www.linkedin.com/in/gopi-krishna-rajarapu)
- Email: gopikrishnarajarapu7@gmail.com

If you found this project useful, please consider giving it a ⭐.
