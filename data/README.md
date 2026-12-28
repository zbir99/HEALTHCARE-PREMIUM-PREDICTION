# Data Folder (Private — Not Included on GitHub)

To protect data privacy, **no real datasets (`.xlsx`, `.csv`, etc.) are uploaded to this repository**.

This file only describes the *shape* of the data (column names and meaning)—like showing the blank form without showing anyone's filled-in answers.

---

## Expected Local Files

Place these Excel files in the **project root folder** (where the notebooks live) if you want to re-run the notebooks locally:

| File Name | Who Is In It? | Approximate Size |
|---|---|---|
| `premiums.xlsx` | Everyone (all ages) | 50,000 rows × 13 columns |
| `premiums_with_gr.xlsx` | Everyone + `Genetical_Risk` column *(used in `data_segmentation.ipynb`)* | 50,000 rows × 14 columns |
| `premiums_young.xlsx` | Created by splitting: `Age <= 25` | 20,096 rows × 13 columns |
| `premiums_rest.xlsx` | Created by splitting: `Age > 25` | 29,904 rows × 13 columns |
| `premiums_young_with_gr.xlsx` | Created by splitting: `Age <= 25` + `Genetical_Risk` | 20,096 rows × 14 columns |
| `premiums_rest_with_gr.xlsx` | Created by splitting: `Age > 25` + `Genetical_Risk` | 29,904 rows × 14 columns |

All `.xlsx` files are automatically blocked by `.gitignore` so they cannot be pushed to GitHub by accident.

---

## Column Guide (No Real Rows Shown)

| Column Name | Plain-English Meaning | Type / Example Categories |
|---|---|---|
| `Age` | Person's age in years | Number |
| `Gender` | Gender | `Male`, `Female` |
| `Region` | Area where the person lives | `Northeast`, `Northwest`, `Southeast`, `Southwest` |
| `Marital_status` | Married or not | `Married`, `Unmarried` |
| `Number Of Dependants` | How many family members rely on them | Whole number *(negative typos are converted to positive)* |
| `BMI_Category` | Body weight category | `Underweight`, `Normal`, `Overweight`, `Obesity` |
| `Smoking_Status` | Smoking habit | `No Smoking`, `Occasional`, `Regular` *(duplicate labels cleaned)* |
| `Employment_Status` | Type of job | `Salaried`, `Self-Employed`, `Freelancer` |
| `Income_Level` | Broad income bracket | `<10L`, `10L - 25L`, `25L - 40L`, `> 40L` *(dropped later to avoid repeating `Income_Lakhs`)* |
| `Income_Lakhs` | Exact yearly income (in lakhs) | Number |
| `Medical History` | Past health conditions (up to 2 joined with ` & `) | `No Disease`, `Diabetes`, `Heart disease`, `High blood pressure`, `Thyroid` |
| `Insurance_Plan` | Plan tier chosen | `Bronze` (1), `Silver` (2), `Gold` (3) |
| `Genetical_Risk` | Family/genetic health risk score *(in `_with_gr` files)* | Number |
| `Annual_Premium_Amount` | **What we want to predict** (yearly insurance price) | Number |
