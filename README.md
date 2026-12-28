# Health Insurance Premium Prediction

[![Live Streamlit App](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://healthcare-premium-prediction-t5vyje9seytrbaul74oybr.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Regressor-189AB4)](https://xgboost.readthedocs.io/)

**Try it live:** [Open the Health Insurance Cost Predictor](https://healthcare-premium-prediction-t5vyje9seytrbaul74oybr.streamlit.app/)

**One-sentence summary:** This project teaches a computer to guess how much a person's yearly health insurance should cost accurately and fairly by learning from age, lifestyle, income, and health history, and serves the trained models as a live Streamlit web app.

> **Privacy Note:** The raw Excel datasets are **intentionally hidden and NOT pushed to GitHub**. You can still test the [live web app](https://healthcare-premium-prediction-t5vyje9seytrbaul74oybr.streamlit.app/) right away or see the blank schema in [`data/README.md`](data/README.md).

---

## 1. The Big Idea (Explained Simply)

Imagine you are an insurance agent trying to quote a fair yearly price for a new customer.

- At first, we tried **one single rulebook (one model)** for *every* customer, from 18-year-olds to seniors.
- It did *okay* on average, **but almost 1 out of 3 guesses (29.97%) was off by more than 10%**. In real pricing, that's too inaccurate.
- When we zoomed in on *where* the mistakes happened, we discovered a huge clue:
  1. **Young adults (age 25 and under)** play by *different rules* than **older adults (over 25)**. Without extra info, the model could barely explain young adults' prices (`R² = 0.60`, and **73.08%** of guesses were off by >10%).
  2. Adding **Genetic Risk** (`Genetical_Risk`, inherited/family health risk) unlocked the missing puzzle piece for young adults!

**The simple fix:** Instead of forcing one model to learn everyone at once, we split customers into **two teams**:
- **Age 25 or younger** → simple **Linear Regression** model (with Genetic Risk)
- **Older than 25** → smart **XGBoost** model

Result: Mistakes greater than 10% dropped from **29.97%** down to **2.14%** (young) and **0.32%** (older)!

---

## 2. How the Project Flows

```mermaid
graph LR
    A["Private Excel Data (Hidden)"] --> B["data_segmentation.ipynb"]
    B --> C["Young Group: Age 25 or under + Genetic Risk"]
    B --> D["Older Group: Age over 25"]
    C --> E["Linear Regression Model"]
    D --> F["Tuned XGBoost Model"]
    E --> G["model_young.joblib and scaler_young.joblib"]
    F --> H["model_rest.joblib and scaler_rest.joblib"]
    G --> I["prediction_helper.py"]
    H --> I
    I --> J["main.py (Streamlit Web App)"]
```

Think of the `.ipynb` notebooks as the **kitchen where we cooked and tested the recipes**, the `artifacts/` folder as the **finished, bottled sauce**, `prediction_helper.py` as the **waiter picking the right sauce**, and `main.py` as the **menu page customers click**.

---

## 3. Results Comparison (What Actually Improved)

We judged every model by two questions:
1. **R² Score (closer to 1.0 is better):** *Out of 100%, how much of the price pattern did the model understand?*
2. **Extreme Errors > 10% (closer to 0% is better):** *How often was the model's price guess off by more than 10% from the real price?*

| Experiment | Group | Best Model | R² Score (Test / CV) | Guesses Off by > 10% |
|---|---|---|---|---|
| Baseline (one model for all) | All ages (14,973 test rows) | XGBoost | 0.978 test (0.981 CV) | **29.97%** (4,487 rows) |
| Split, no Genetic Risk | Age ≤ 25 (6,026 test rows) | Linear Regression | 0.605 test | **73.08%** (4,404 rows) |
| Split + Genetic Risk | Age ≤ 25 (6,026 test rows) | **Linear Regression** | **0.989 test** | **2.14%** (129 rows) |
| Split (older group) | Age > 25 (8,947 test rows) | **Tuned XGBoost** | **0.997 CV** (0.995 untuned test) | **0.32%** (29 rows) |

> **Why did a simpler model beat XGBoost for young adults?**  
> Once `Genetical_Risk` was added, young adults' prices followed a clean, straight-line pattern. A simpler model (**Linear Regression**) captured that pattern slightly better than a complex tree model, and it is easier to explain to a business team.

*Baseline test RMSE for reference:* Linear Regression `2,272.80` | Ridge `2,272.81` | XGBoost (untuned) `1,250.23`.  
*Winning tuned XGBoost settings for Age > 25:* `n_estimators=50`, `max_depth=5`, `learning_rate=0.1` (3-fold cross-validation).  
*Full audit check (`prediction_helper.predict()` parity vs. direct batch model prediction: `0 INR` max difference across both segments):*  
- **Young (`Age <= 25`, 30% test split, `n = 6,026`):** `R² = 0.9887`, `MAE = 251.6`, `RMSE = 292.8`, `MAPE = 3.48%`, `P50 = 3.05%`, `P95 = 8.46%`, `2.14%` errors > 10% (`129` rows)  
- **Young (full cleaned dataset, `n = 20,086`):** `R² = 0.9884`, `MAE = 254.2`, `RMSE = 295.8`, `MAPE = 3.50%`, `1.98%` errors > 10% (`398` rows)  
- **Older (`Age > 25`, 30% test split, `n = 8,947`):** `R² = 0.9971`, `MAE = 303.3`, `RMSE = 373.6`, `MAPE = 1.67%`, `P50 = 1.30%`, `P95 = 4.58%`, `0.32%` errors > 10% (`29` rows)  
- **Older (full cleaned dataset, `n = 29,822`):** `R² = 0.9972`, `MAE = 301.4`, `RMSE = 370.0`, `MAPE = 1.66%`, `0.35%` errors > 10% (`104` rows)

---

## 4. Every File Explained Simply

Below is **every file** in this repository, plus the private local files that stay hidden on my computer, explained in plain everyday English.

### Streamlit Web App (Prediction Layer)

| File | Simple Explanation (What is it & Why do we need it?) |
|---|---|
| `main.py` | **The web page.** Dark-gold roadmap-style Streamlit app with a quick guide, live auto-updating estimates in USD (with editable FX rate), change delta chip, `Medical History` risk bar, and side-by-side `Bronze / Silver / Gold` comparison. |
| `prediction_helper.py` | **The brain behind the app.** Loads the saved models from `artifacts/`, turns user inputs into the exact 18 model features, routes `Age <= 25` or `Age > 25`, exposes `get_model_info(age)` from the loaded estimator, scales inputs, and returns the predicted price. |
| `.streamlit/config.toml` | **The visual theme file.** Tells Streamlit to use the matching dark charcoal and golden-yellow color palette by default. |

### Project Setup & Docs

| File | Simple Explanation (What is it & Why do we need it?) |
|---|---|
| `README.md` | **The front door of the project.** Explains what this project does, what we discovered, and how every file fits together so anyone can read it in 2 minutes. |
| `.gitignore` | **The bouncer at the door.** A checklist telling Git *"do NOT upload these files to GitHub."* It keeps all private `.xlsx`/`.csv` datasets and temporary backup folders off the internet. |
| `requirements.txt` | **The app shopping list.** Compatible Python library versions (`>=`) needed to run the Streamlit web app across Python 3.10+. |
| `requirements-dev.txt` | **The notebook shopping list.** Adds extra tools (`matplotlib`, `seaborn`, `statsmodels`, `openpyxl`, `jupyter`) needed only if you want to re-run the training notebooks. |
| `LICENSE` | **The usage rules.** Standard Apache 2.0 license text describing how the repository can be reused (see Attribution below). |
| `data/README.md` | **The blank form.** Describes what columns the hidden Excel files have (like `Age`, `Smoking_Status`, `Income_Lakhs`) without showing any real customer rows. |

### Notebooks (Step-by-Step Experiments)

| File | Simple Explanation (What it does & What we learned) |
|---|---|
| `data_segmentation.ipynb` | **The sorting desk.** Loads the full 50,000-row Excel file and splits it into two smaller spreadsheets: **young adults** (`Age <= 25`, 20,096 rows) and **everyone else** (`Age > 25`, 29,904 rows), both with and without the `Genetical_Risk` column. |
| `ml_premium_prediction.ipynb` | **First try: one model for everyone.** Cleans the data (removes missing values, duplicates, negative dependant typos, extreme outliers), turns medical conditions into a simple `0–1` risk score, removes redundant columns using VIF, and tests Linear Regression, Ridge, and XGBoost. Showed us **29.97%** of guesses were off by >10%, proving we needed a smarter approach. |
| `ml_premium_prediction_young.ipynb` | **Testing young adults *without* Genetic Risk.** Runs the same cleaning and training only on `Age <= 25`. Score collapsed to `R² = 0.605` with **73.08%** big errors, proving something important was missing for young people! |
| `ml_premium_prediction_young_with_gr.ipynb` | **The breakthrough for young adults.** Repeats the young-adult experiment *with* `Genetical_Risk`. Accuracy shot up to `R² = 0.989` and big errors dropped to **2.14%**. Saves the winning **Linear Regression** model and scaler into `artifacts/`. |
| `ml_premium_prediction_rest.ipynb` | **Testing older adults (`Age > 25`).** Trains Linear Regression, Ridge, and tuned XGBoost on older customers. Tuned XGBoost reached `0.997` CV R² with only **0.32%** big errors. |
| `ml_premium_prediction_rest_with_gr.ipynb` | **Final older-adult notebook (matching inputs).** Same data and exact same performance as `ml_premium_prediction_rest.ipynb`, plus it adds a placeholder column `Genetical_Risk = 0` so both saved models expect the same column layout. Saves the winning **XGBoost** model and scaler into `artifacts/`. |

### Saved Model Files (`artifacts/`: The Trained "Brains")

Once a model finishes learning from the data, we save it to a `.joblib` file so we don't have to re-train it every time we want a new prediction.

| File | Simple Explanation |
|---|---|
| `artifacts/model_young.joblib` | **The saved brain for Age ≤ 25.** Stores the trained Linear Regression formula that predicts yearly premiums for young customers. |
| `artifacts/scaler_young.joblib` | **The measuring tape for Age ≤ 25.** Before feeding numbers to the young model, they must be shrunk to a 0–1 scale using the *exact same* min/max ruler used during training. This file remembers that ruler and the list of scaled columns (`cols_to_scale`). |
| `artifacts/model_rest.joblib` | **The saved brain for Age > 25.** Stores the trained, tuned XGBoost model for older customers. |
| `artifacts/scaler_rest.joblib` | **The measuring tape for Age > 25.** Same idea as `scaler_young.joblib`, built specifically for the older-adult model. |

### Private Local Files (NOT Pushed to GitHub)

These files stay only on my local machine and are blocked by `.gitignore`:

| File / Folder | Why It Is Hidden |
|---|---|
| `premiums.xlsx`, `premiums_with_gr.xlsx` | Original full datasets (50,000 rows). Hidden for data privacy. |
| `premiums_young.xlsx`, `premiums_young_with_gr.xlsx` | Split Excel files for `Age <= 25` (20,096 rows). Hidden for data privacy. |
| `premiums_rest.xlsx`, `premiums_rest_with_gr.xlsx` | Split Excel files for `Age > 25` (29,904 rows). Hidden for data privacy. |
| `.ipynb_checkpoints/` | Temporary auto-save backups created by Jupyter. Safe to ignore. |

---

## 5. Quick Glossary (No-Jargon Version)

- **Linear Regression:** Finding the best straight-line recipe (e.g., *"add X dollars for each year of age, add Y dollars if smoker"*).
- **Ridge Regression:** Linear Regression with a tiny seatbelt that stops the recipe from leaning too heavily on any single clue.
- **XGBoost:** Like asking a team of small decision-tree experts one after another, where each new tree focuses on fixing the mistakes of the previous ones.
- **Feature Engineering (`normalized_risk_score`):** Turning messy text like `"Diabetes & Heart disease"` into a clean number between `0` and `1` so math models can understand it.
- **Scaling (`MinMaxScaler`):** Resizing different numbers (like age `18–60` and income `1–100`) onto the same `0–1` ruler so big numbers don't drown out small numbers.
- **VIF (Variance Inflation Factor):** A "copycat detector." Since `income_level` and `income_lakhs` tell the same story, we drop `income_level` so the model doesn't count income twice.
- **Cross-Validation (`RandomizedSearchCV`):** Practice exams before the final exam: trying different model settings across multiple data slices to pick the most reliable one.
- **Extreme Error (> 10%):** Any prediction that misses the real price by more than 10% up or down.

---

## 6. Good Practices I Followed (And Why They Matter)

Every choice below solves a real problem, explained simply:

- **Built a simple baseline first:** Started with one basic model for everyone before trying fancy fixes, so we had a clear "score to beat."
- **Looked past average accuracy (error analysis):** Average `R² = 0.978` looked great on paper, but checking **errors > 10%** exposed that nearly 1 in 3 predictions was way off. That single check saved the project.
- **Used business sense for outliers:** Instead of blindly cutting high earners using a textbook IQR rule, capped only the extreme top `0.1%` (`99.9th` percentile) of income so real high-income customers stayed in the data.
- **Cleaned messy labels & typos carefully:** Fixed negative dependant counts (`.abs()`), removed missing/duplicate rows, and merged duplicate text labels (`"Does Not Smoke"`, `"Not Smoking"`, `"Smoking=0"` → `"No Smoking"`).
- **Turned text into meaningful numbers (domain features):** Converted medical history strings like `"Diabetes & Heart disease"` into a simple `0–1` risk score instead of leaving messy text columns.
- **Encoded categories the right way:** Used ordered numbers for ranked choices (`Bronze = 1, Silver = 2, Gold = 3`) and one-hot encoding with `drop_first=True` for unranked choices (like region) to avoid redundant columns.
- **Checked for "copycat" features (VIF):** Used Variance Inflation Factor to catch that `income_level` repeated `income_lakhs`, and dropped the duplicate so the model didn't double-count income.
- **Picked simplicity when it won:** For `Age <= 25`, chose **Linear Regression** over XGBoost because it was *more* accurate (`0.989` vs `0.988`), faster, and easier to explain.
- **Kept results reproducible:** Fixed random seeds (`random_state=10` for train/test splits, `random_state=42` for `RandomizedSearchCV`) and used 3-fold cross-validation to tune XGBoost.
- **Bundled each scaler with its column list:** Saved `{'scaler': scaler, 'cols_to_scale': cols_to_scale}` together in `.joblib` so predictions apply the exact same `0–1` ruler used during training.
- **Separated UI from prediction logic:** `main.py` only handles the Streamlit interface, while `prediction_helper.py` handles preprocessing, scaling, model routing, and safe relative artifact paths via `pathlib`.
- **Protected private data:** Blocked all `.xlsx`/`.csv` datasets with `.gitignore`, documented only the blank schema in `data/README.md`, and explained every file clearly for non-technical readers.

---

## 7. Full Journey: From Problem to Production

Here is every step of a real-world machine learning project, showing clearly what is **already done** and what comes **next for production**:

```mermaid
graph TD
    subgraph DONE["Completed Steps"]
        P1["Step 1: Problem and Goal"] --> P2["Step 2: Data and Privacy"]
        P2 --> P3["Step 3: EDA and Cleaning"]
        P3 --> P4["Step 4: Features and VIF"]
        P4 --> P5["Step 5: Baseline Model"]
        P5 --> P6["Step 6: Error Analysis and Split"]
        P6 --> P7["Step 7: Tuning and Selection"]
        P7 --> P8["Step 8: Save Artifacts"]
        P8 --> P9["Step 9: Streamlit Web App"]
        P9 --> P10["Step 10: Cloud Deployment"]
    end
    subgraph NEXT["Next Improvements"]
        P11["Step 11: Leak-Free Pipeline"] --> P12["Step 12: Tests, CI and Monitoring"]
    end
    P10 --> P11
```

| Step | Status | Simple Explanation (What Happens Here) |
|---|---|---|
| **1. Problem Definition** | ✅ Done | Define the goal: predict yearly health insurance cost and keep guesses within **10%** of the real price. |
| **2. Data & Privacy Setup** | ✅ Done | Load the 50,000-row dataset locally, hide raw `.xlsx` files via `.gitignore`, and share only the blank schema in `data/README.md`. |
| **3. EDA & Data Cleaning** | ✅ Done | Explore distributions, drop missing/duplicate rows, fix negative typos, merge messy smoking labels, and trim only the top 0.1% income outliers. |
| **4. Feature Engineering & Selection** | ✅ Done | Build `normalized_risk_score`, encode text columns properly, scale numbers to `0–1`, and drop redundant `income_level` using VIF. |
| **5. Baseline Model** | ✅ Done | Train one model for all ages first. Result: `R² = 0.978` XGBoost, **29.97%** extreme errors (not accurate enough yet). |
| **6. Error Analysis & Iteration** | ✅ Done | Investigate big mistakes → split by `Age <= 25` vs `Age > 25` → discover `Genetical_Risk` is critical for young adults. |
| **7. Tuning & Model Selection** | ✅ Done | Compare Linear, Ridge, and tuned XGBoost (3-fold `RandomizedSearchCV`). Keep **Linear Regression** for young (`2.14%` extreme errors) and **XGBoost** for older (`0.32%`). |
| **8. Packaging Model Artifacts** | ✅ Done | Save both trained models and their scalers into `artifacts/*.joblib` so they can be reused without re-training. |
| **9. Serving (Streamlit App)** | ✅ Done | `main.py` and `prediction_helper.py` turn the saved models into an interactive web app that routes `Age <= 25` to the young model and `Age > 25` to the older model. |
| **10. Cloud Deployment** | ✅ Done | Deployed live on Streamlit Community Cloud: [Open Live App](https://healthcare-premium-prediction-t5vyje9seytrbaul74oybr.streamlit.app/). |
| **11. Leak-Free Pipeline** | 🔜 Next | Wrap cleaning, outlier caps, risk-score normalization, and scaling inside a **leak-free `sklearn.Pipeline`** fit *only* on training data; remove dummy columns (`income_level` in scaler, `Genetical_Risk = 0` in rest); log full **RMSE, MAE, and MAPE** across all splits. |
| **12. Tests, CI & Monitoring** | 🔜 Next | Add `pytest` unit tests for `prediction_helper.py`, automate checks with GitHub Actions, track input drift over time, and retrain when prediction error climbs. |

---

## 8. How to Run This Project Locally

### Option A: Run the Streamlit Web App (No Excel Data Needed!)

Works with Python 3.10+ (including 3.11, 3.12, and Streamlit Cloud).

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate      # On Windows
# source .venv/bin/activate # On Mac/Linux

# 2. Install app dependencies
pip install -r requirements.txt

# 3. Launch the web app
streamlit run main.py
```

### Option B: Re-Run the Training Notebooks (Requires Private `.xlsx` Files)

Place your `.xlsx` files matching [`data/README.md`](data/README.md) in the project root folder, then run:

```bash
pip install -r requirements-dev.txt
jupyter notebook
```

Run in this order:
1. `data_segmentation.ipynb` *(creates the age-split `.xlsx` files locally)*
2. `ml_premium_prediction.ipynb` *(baseline)*
3. `ml_premium_prediction_young_with_gr.ipynb` *(saves `model_young` + `scaler_young`)*
4. `ml_premium_prediction_rest_with_gr.ipynb` *(saves `model_rest` + `scaler_rest`)*

---

## Attribution

Project structure and Streamlit app files (`main.py`, `prediction_helper.py`) are based on the **Codebasics ML Course** (`codebasics.io`). See the header comments in those files for original attribution.
