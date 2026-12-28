# Health Insurance Premium Prediction

**One-sentence summary:** This project teaches a computer to guess how much a person's yearly health insurance should cost—accurately and fairly—by learning from age, lifestyle, income, and health history.

> **Privacy Note:** The raw Excel datasets are **intentionally hidden and NOT pushed to GitHub**. You can still understand the entire project below, and see the blank schema in [`data/README.md`](data/README.md).

---

## 1. The Big Idea (Explained Simply)

Imagine you are an insurance agent trying to quote a fair yearly price for a new customer.

- At first, we tried **one single rulebook (one model)** for *every* customer, from 18-year-olds to seniors.
- It did *okay* on average, **but almost 1 out of 3 guesses (29.97%) was off by more than 10%**. In real pricing, that's too inaccurate.
- When we zoomed in on *where* the mistakes happened, we discovered a huge clue:
  1. **Young adults (age 25 and under)** play by *different rules* than **older adults (over 25)**. Without extra info, the model could barely explain young adults' prices (`R² = 0.60`, and **73.08%** of guesses were off by >10%).
  2. Adding **Genetic Risk** (`Genetical_Risk` — inherited/family health risk) unlocked the missing puzzle piece for young adults!

**The simple fix:** Instead of forcing one model to learn everyone at once, we split customers into **two teams**:
- **Age 25 or younger** → simple **Linear Regression** model (with Genetic Risk)
- **Older than 25** → smart **XGBoost** model

Result: Mistakes greater than 10% dropped from **29.97%** down to **2.14%** (young) and **0.32%** (older)!

---

## 2. How the Project Flows

```mermaid
flowchart LR
    A["Private Excel Data (Hidden via .gitignore)"] --> B["data_segmentation.ipynb (Split by Age <= 25 vs > 25)"]
    B --> C["Young Group (Age <= 25 + Genetic Risk)"]
    B --> D["Older Group (Age > 25)"]
    C --> E["Linear Regression Model"]
    D --> F["Tuned XGBoost Model"]
    E --> G["artifacts/model_young.joblib + scaler_young.joblib"]
    F --> H["artifacts/model_rest.joblib + scaler_rest.joblib"]
```

Think of the `.ipynb` notebooks as the **kitchen where we cooked and tested the recipes**, and the `artifacts/` folder as the **finished, bottled sauce** ready to serve without re-cooking everything from scratch.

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
> Once `Genetical_Risk` was added, young adults' prices followed a clean, straight-line pattern. A simpler model (**Linear Regression**) captured that pattern slightly better than a complex tree model—and is easier to explain to a business team.

*Baseline test RMSE for reference:* Linear Regression `2,272.80` | Ridge `2,272.81` | XGBoost (untuned) `1,250.23`.  
*Winning tuned XGBoost settings for Age > 25:* `n_estimators=50`, `max_depth=5`, `learning_rate=0.1` (3-fold cross-validation).

---

## 4. Every File Explained Simply (Feynman Method)

Below is **every file** in this repository—and the private local files that stay hidden on my computer—explained in plain everyday English.

### Project Setup & Docs

| File | Simple Explanation (What is it & Why do we need it?) |
|---|---|
| `README.md` | **The front door of the project.** Explains what this project does, what we discovered, and how every file fits together so anyone can read it in 2 minutes. |
| `.gitignore` | **The bouncer at the door.** A checklist telling Git *"do NOT upload these files to GitHub."* It keeps all private `.xlsx`/`.csv` datasets and temporary backup folders off the internet. |
| `requirements.txt` | **The shopping list.** Lists every Python tool (library) needed to run the notebooks so someone else can install the exact toolkit in one command. |
| `data/README.md` | **The blank form.** Describes what columns the hidden Excel files have (like `Age`, `Smoking_Status`, `Income_Lakhs`) without showing any real customer rows. |

### Notebooks (Step-by-Step Experiments)

| File | Simple Explanation (What it does & What we learned) |
|---|---|
| `data_segmentation.ipynb` | **The sorting desk.** Loads the full 50,000-row Excel file and splits it into two smaller spreadsheets: **young adults** (`Age <= 25`, 20,096 rows) and **everyone else** (`Age > 25`, 29,904 rows)—both with and without the `Genetical_Risk` column. |
| `ml_premium_prediction.ipynb` | **First try: one model for everyone.** Cleans the data (removes missing values, duplicates, negative dependant typos, extreme outliers), turns medical conditions into a simple `0–1` risk score, removes redundant columns using VIF, and tests Linear Regression, Ridge, and XGBoost. Showed us **29.97%** of guesses were off by >10%—proving we needed a smarter approach. |
| `ml_premium_prediction_young.ipynb` | **Testing young adults *without* Genetic Risk.** Runs the same cleaning and training only on `Age <= 25`. Score collapsed to `R² = 0.605` with **73.08%** big errors—proving something important was missing for young people! |
| `ml_premium_prediction_young_with_gr.ipynb` | **The breakthrough for young adults.** Repeats the young-adult experiment *with* `Genetical_Risk`. Accuracy shot up to `R² = 0.989` and big errors dropped to **2.14%**. Saves the winning **Linear Regression** model and scaler into `artifacts/`. |
| `ml_premium_prediction_rest.ipynb` | **Testing older adults (`Age > 25`).** Trains Linear Regression, Ridge, and tuned XGBoost on older customers. Tuned XGBoost reached `0.997` CV R² with only **0.32%** big errors. |
| `ml_premium_prediction_rest_with_gr.ipynb` | **Final older-adult notebook (matching inputs).** Same data and exact same performance as `ml_premium_prediction_rest.ipynb`, plus it adds a placeholder column `Genetical_Risk = 0` so both saved models expect the same column layout. Saves the winning **XGBoost** model and scaler into `artifacts/`. |

### Saved Model Files (`artifacts/` — The Trained "Brains")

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
- **Cross-Validation (`RandomizedSearchCV`):** Practice exams before the final exam—trying different model settings across multiple data slices to pick the most reliable one.
- **Extreme Error (> 10%):** Any prediction that misses the real price by more than 10% up or down.

---

## 6. Good Practices I Followed (And Why They Matter)

Every choice below solves a real problem—explained simply:

- **Built a simple baseline first** — Started with one basic model for everyone before trying fancy fixes, so we had a clear "score to beat."
- **Looked past average accuracy (error analysis)** — Average `R² = 0.978` looked great on paper, but checking **errors > 10%** exposed that nearly 1 in 3 predictions was way off. That single check saved the project.
- **Used business sense for outliers** — Instead of blindly cutting high earners using a textbook IQR rule, capped only the extreme top `0.1%` (`99.9th` percentile) of income so real high-income customers stayed in the data.
- **Cleaned messy labels & typos carefully** — Fixed negative dependant counts (`.abs()`), removed missing/duplicate rows, and merged duplicate text labels (`"Does Not Smoke"`, `"Not Smoking"`, `"Smoking=0"` → `"No Smoking"`).
- **Turned text into meaningful numbers (domain features)** — Converted medical history strings like `"Diabetes & Heart disease"` into a simple `0–1` risk score instead of leaving messy text columns.
- **Encoded categories the right way** — Used ordered numbers for ranked choices (`Bronze = 1, Silver = 2, Gold = 3`) and one-hot encoding with `drop_first=True` for unranked choices (like region) to avoid redundant columns.
- **Checked for "copycat" features (VIF)** — Used Variance Inflation Factor to catch that `income_level` repeated `income_lakhs`, and dropped the duplicate so the model didn't double-count income.
- **Picked simplicity when it won** — For `Age <= 25`, chose **Linear Regression** over XGBoost because it was *more* accurate (`0.989` vs `0.988`), faster, and easier to explain.
- **Kept results reproducible** — Fixed random seeds (`random_state=10` for train/test splits, `random_state=42` for `RandomizedSearchCV`) and used 3-fold cross-validation to tune XGBoost.
- **Bundled each scaler with its column list** — Saved `{'scaler': scaler, 'cols_to_scale': cols_to_scale}` together in `.joblib` so predictions apply the exact same `0–1` ruler used during training.
- **Protected private data** — Blocked all `.xlsx`/`.csv` datasets with `.gitignore`, documented only the blank schema in `data/README.md`, and explained every file clearly for non-technical readers.

---

## 7. Full Journey: From Problem to Production

Here is every step of a real-world machine learning project—showing clearly what is **already done** and what comes **next for production**:

```mermaid
flowchart LR
    P1["1. Problem & Goal (Done)"] --> P2["2. Data & Privacy (Done)"]
    P2 --> P3["3. EDA & Cleaning (Done)"]
    P3 --> P4["4. Features & VIF (Done)"]
    P4 --> P5["5. Baseline Model (Done)"]
    P5 --> P6["6. Error Analysis & Split (Done)"]
    P6 --> P7["7. Tuning & Selection (Done)"]
    P7 --> P8["8. Save Artifacts (Done)"]
    P8 --> P9["9. Leak-Free Pipeline (Next)"]
    P9 --> P10["10. Tests & CI (Next)"]
    P10 --> P11["11. App / API Router (Next)"]
    P11 --> P12["12. Deploy & Monitor (Next)"]
```

| Step | Status | Simple Explanation (What Happens Here) |
|---|---|---|
| **1. Problem Definition** | ✅ Done | Define the goal: predict yearly health insurance cost and keep guesses within **10%** of the real price. |
| **2. Data & Privacy Setup** | ✅ Done | Load the 50,000-row dataset locally, hide raw `.xlsx` files via `.gitignore`, and share only the blank schema in `data/README.md`. |
| **3. EDA & Data Cleaning** | ✅ Done | Explore distributions, drop missing/duplicate rows, fix negative typos, merge messy smoking labels, and trim only the top 0.1% income outliers. |
| **4. Feature Engineering & Selection** | ✅ Done | Build `normalized_risk_score`, encode text columns properly, scale numbers to `0–1`, and drop redundant `income_level` using VIF. |
| **5. Baseline Model** | ✅ Done | Train one model for all ages first. Result: `R² = 0.978` XGBoost, **29.97%** extreme errors—not accurate enough yet. |
| **6. Error Analysis & Iteration** | ✅ Done | Investigate big mistakes → split by `Age <= 25` vs `Age > 25` → discover `Genetical_Risk` is critical for young adults. |
| **7. Tuning & Model Selection** | ✅ Done | Compare Linear, Ridge, and tuned XGBoost (3-fold `RandomizedSearchCV`). Keep **Linear Regression** for young (`2.14%` extreme errors) and **XGBoost** for older (`0.32%`). |
| **8. Packaging Model Artifacts** | ✅ Done | Save both trained models and their scalers into `artifacts/*.joblib` so they can be reused without re-training. |
| **9. Production-Grade Pipeline** | 🔜 Next | Wrap cleaning, outlier caps, risk-score normalization, and scaling inside a **leak-free `sklearn.Pipeline`** fit *only* on training data; remove dummy columns (`income_level` in scaler, `Genetical_Risk = 0` in rest); log **RMSE, MAE, and MAPE** for every model. |
| **10. Refactor, Tests & CI** | 🔜 Next | Move notebook code into clean Python modules (`src/preprocessing.py`, `src/train.py`, `src/predict.py`), add `pytest` unit tests, and run checks automatically with GitHub Actions. |
| **11. Serving (App / API)** | 🔜 Next | Build a Streamlit web app or FastAPI endpoint that takes a new customer's info and routes `age <= 25` → young model, `age > 25` → older model. |
| **12. Deployment & Monitoring** | 🔜 Next | Package with Docker, host on the cloud, track if real-world inputs drift over time, and retrain when prediction error starts creeping up. |

---

## 8. How to Run This Project Locally

Because the datasets are private, you need your own `.xlsx` files matching [`data/README.md`](data/README.md) in the project root folder.

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate      # On Windows
# source .venv/bin/activate # On Mac/Linux

# 2. Install required libraries
pip install -r requirements.txt

# 3. Start Jupyter Notebook
jupyter notebook
```

Then run in this order:
1. `data_segmentation.ipynb` *(creates the age-split `.xlsx` files locally)*
2. `ml_premium_prediction.ipynb` *(baseline)*
3. `ml_premium_prediction_young_with_gr.ipynb` *(saves `model_young` + `scaler_young`)*
4. `ml_premium_prediction_rest_with_gr.ipynb` *(saves `model_rest` + `scaler_rest`)*
