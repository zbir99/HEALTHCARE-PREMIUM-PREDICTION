# codebasics ML course: codebasics.io, all rights reserved
# UI redesign inspired by dark gold roadmap style

import streamlit as st
from prediction_helper import predict, calculate_normalized_risk, get_model_info

# ------------------------------------------------------------------
# Page Config
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Health Insurance Cost Predictor",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ------------------------------------------------------------------
# Custom CSS (Deep charcoal + glowing gold + crisp white + red accents)
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', system-ui, -apple-system, sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 18% 8%, rgba(245, 197, 24, 0.08), transparent 34%),
            radial-gradient(circle at 85% 24%, rgba(230, 57, 70, 0.06), transparent 32%),
            #0B0B0C;
        color: #F5F5F5;
    }

    .block-container {
        max-width: 900px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    /* Hero section */
    .hero-wrap {
        text-align: center;
        padding: 0.5rem 0 1.25rem 0;
    }
    .hero-title {
        font-size: 2.75rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #FFFFFF;
        margin: 0;
        line-height: 1.15;
    }
    .hero-underline {
        display: block;
        margin: 0.15rem auto 0.65rem auto;
        width: 310px;
        max-width: 82%;
    }
    .hero-sub {
        color: #C9C9CE;
        font-size: 1.05rem;
        font-weight: 500;
        margin: 0 0 1rem 0;
    }
    .hero-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.4rem 1.05rem;
        border: 1px solid rgba(245, 197, 24, 0.55);
        border-radius: 999px;
        background: rgba(245, 197, 24, 0.07);
        color: #F5C518;
        font-size: 0.85rem;
        font-weight: 600;
        box-shadow: 0 0 18px rgba(245, 197, 24, 0.12);
    }

    /* Glowing roadmap strip (Quick Guide) */
    .roadmap-wrap {
        position: relative;
        margin: 1.75rem 0 1.5rem 0;
        padding: 1.15rem 0.75rem 1rem 0.75rem;
        background: #111113;
        border: 1px solid #26262B;
        border-radius: 18px;
    }
    .roadmap-label {
        text-align: center;
        font-size: 0.75rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: #F5C518;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .roadmap-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.75rem;
        position: relative;
    }
    .roadmap-road {
        position: absolute;
        top: 15px;
        left: 11%;
        right: 11%;
        height: 4px;
        background: repeating-linear-gradient(
            90deg,
            #F5C518 0px,
            #F5C518 10px,
            transparent 10px,
            transparent 18px
        );
        box-shadow: 0 0 14px rgba(245, 197, 24, 0.55);
        z-index: 0;
    }
    .rm-step {
        position: relative;
        z-index: 1;
        text-align: center;
        padding: 0 0.25rem;
    }
    .rm-node {
        width: 34px;
        height: 34px;
        margin: 0 auto 0.55rem auto;
        border-radius: 50%;
        background: #0B0B0C;
        border: 3px solid #F5C518;
        box-shadow: 0 0 14px rgba(245, 197, 24, 0.55);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.78rem;
        font-weight: 800;
        color: #F5C518;
    }
    .rm-node.white {
        border-color: #F8F9FA;
        color: #F8F9FA;
        box-shadow: 0 0 12px rgba(248, 249, 250, 0.35);
    }
    .rm-node.red {
        border-color: #E63946;
        color: #FF6B77;
        box-shadow: 0 0 14px rgba(230, 57, 70, 0.5);
    }
    .rm-title {
        font-size: 0.86rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.15rem;
    }
    .rm-desc {
        font-size: 0.74rem;
        color: #9E9EA8;
        line-height: 1.3;
    }

    @media (max-width: 700px) {
        .hero-title { font-size: 2rem; }
        .roadmap-grid { grid-template-columns: repeat(2, 1fr); gap: 1rem; }
        .roadmap-road { display: none; }
    }

    /* Native bordered containers styled like roadmap cards */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(180deg, #151518 0%, #111113 100%);
        border: 1px solid #2A2A31 !important;
        border-radius: 16px !important;
        padding: 1rem 1.15rem 1.15rem 1.15rem !important;
        margin-bottom: 0.45rem;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(245, 197, 24, 0.45) !important;
        box-shadow: 0 0 22px rgba(245, 197, 24, 0.08);
    }

    /* Step card headers */
    .step-header {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin-bottom: 0.65rem;
        padding-bottom: 0.55rem;
        border-bottom: 1px dashed #2A2A31;
    }
    .step-num {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        min-width: 40px;
        height: 40px;
        border-radius: 11px;
        font-size: 1rem;
        font-weight: 800;
        color: #0B0B0C;
        background: #F5C518;
        box-shadow: 0 0 16px rgba(245, 197, 24, 0.35);
    }
    .step-num.white {
        background: #F8F9FA;
        color: #0B0B0C;
        box-shadow: 0 0 14px rgba(248, 249, 250, 0.22);
    }
    .step-num.red {
        background: #E63946;
        color: #FFFFFF;
        box-shadow: 0 0 16px rgba(230, 57, 70, 0.35);
    }
    .step-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #FFFFFF;
        margin: 0;
        line-height: 1.2;
    }
    .step-sub {
        font-size: 0.8rem;
        color: #9E9EA8;
        margin: 0.1rem 0 0 0;
    }

    /* Vertical glowing road connector between cards */
    .road-connector {
        display: flex;
        justify-content: center;
        align-items: center;
        height: 22px;
        margin: 0;
    }
    .road-connector-line {
        width: 3px;
        height: 22px;
        background: repeating-linear-gradient(
            180deg,
            #F5C518 0px,
            #F5C518 6px,
            transparent 6px,
            transparent 11px
        );
        box-shadow: 0 0 10px rgba(245, 197, 24, 0.55);
    }

    /* Live model route banner */
    .route-pill {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.5rem;
        background: #17171B;
        border: 1px solid #2E2E36;
        border-left: 4px solid #F5C518;
        border-radius: 10px;
        padding: 0.65rem 0.9rem;
        margin: 0.25rem 0 0.9rem 0;
        font-size: 0.85rem;
        color: #DCDCE2;
    }
    .route-badge {
        background: rgba(245, 197, 24, 0.14);
        color: #F5C518;
        border: 1px solid rgba(245, 197, 24, 0.45);
        padding: 0.18rem 0.65rem;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.78rem;
    }

    /* Result card */
    .result-card {
        margin-top: 0.25rem;
        padding: 1.35rem 1.4rem;
        border-radius: 16px;
        background: linear-gradient(135deg, #19160A 0%, #141416 65%);
        border: 1px solid rgba(245, 197, 24, 0.6);
        box-shadow: 0 0 30px rgba(245, 197, 24, 0.14);
    }
    .result-top {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.6rem;
    }
    .result-label {
        font-size: 0.78rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: #F5C518;
        font-weight: 700;
    }
    .live-dot {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        font-size: 0.72rem;
        font-weight: 700;
        color: #4ADE80;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .live-dot::before {
        content: "";
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: #4ADE80;
        box-shadow: 0 0 8px #4ADE80;
    }
    .result-price-row {
        display: flex;
        align-items: baseline;
        flex-wrap: wrap;
        gap: 0.75rem;
        margin: 0.25rem 0 0.85rem 0;
    }
    .result-price {
        font-size: 2.55rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.1;
    }
    .result-unit {
        font-size: 1.05rem;
        font-weight: 600;
        color: #9E9EA8;
    }
    .delta-chip {
        font-size: 0.8rem;
        font-weight: 700;
        padding: 0.2rem 0.6rem;
        border-radius: 999px;
        border: 1px solid #2E2E36;
    }
    .delta-up {
        color: #FF8792;
        background: rgba(230, 57, 70, 0.14);
        border-color: rgba(230, 57, 70, 0.45);
    }
    .delta-down {
        color: #4ADE80;
        background: rgba(74, 222, 128, 0.12);
        border-color: rgba(74, 222, 128, 0.4);
    }
    .result-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.7rem;
        margin-bottom: 0.9rem;
    }
    .result-mini {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid #2C2C33;
        border-radius: 10px;
        padding: 0.6rem 0.75rem;
    }
    .result-mini-label {
        font-size: 0.72rem;
        color: #9E9EA8;
        margin-bottom: 0.15rem;
    }
    .result-mini-val {
        font-size: 0.96rem;
        font-weight: 700;
        color: #FFFFFF;
    }
    .risk-track {
        width: 100%;
        height: 9px;
        border-radius: 999px;
        background: #27272E;
        overflow: hidden;
        margin-top: 0.35rem;
    }
    .risk-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #F5C518 0%, #E63946 100%);
    }

    /* Plan comparison cards */
    .tier-label {
        font-size: 0.75rem;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #B4B4BE;
        font-weight: 700;
        margin: 0.85rem 0 0.45rem 0;
    }
    .tier-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 0.6rem;
    }
    .tier-box {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid #2C2C33;
        border-radius: 10px;
        padding: 0.55rem 0.75rem;
        text-align: center;
    }
    .tier-box.active {
        background: rgba(245, 197, 24, 0.1);
        border-color: #F5C518;
    }
    .tier-name {
        font-size: 0.76rem;
        color: #B4B4BE;
        font-weight: 600;
    }
    .tier-box.active .tier-name {
        color: #F5C518;
    }
    .tier-price {
        font-size: 1.05rem;
        font-weight: 800;
        color: #FFFFFF;
        margin-top: 0.1rem;
    }

    .result-note {
        margin-top: 0.85rem;
        font-size: 0.76rem;
        color: #9E9EA8;
    }

    @media (max-width: 640px) {
        .result-grid, .tier-grid { grid-template-columns: 1fr; }
        .result-price { font-size: 2rem; }
    }

    /* Footer */
    .app-footer {
        text-align: center;
        margin-top: 1.75rem;
        padding-top: 1rem;
        border-top: 1px solid #232329;
        font-size: 0.8rem;
        color: #8F8F9A;
    }
    .app-footer a {
        color: #F5C518;
        text-decoration: none;
        font-weight: 600;
    }

    /* Clean subtle inputs */
    label, .stNumberInput label, .stSelectbox label {
        color: #E5E5EA !important;
        font-weight: 600 !important;
        font-size: 0.86rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Hero Header (Bold Title + Hand-Drawn Golden Underline + Pill)
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-wrap">
        <h1 class="hero-title">Health Insurance Cost Predictor</h1>
        <svg class="hero-underline" viewBox="0 0 320 18" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M4 12 C 85 4, 210 3, 316 11" stroke="#F5C518" stroke-width="6" stroke-linecap="round"/>
        </svg>
        <p class="hero-sub">Change any input below and watch the estimate update live in seconds</p>
        <div class="hero-pill">
            <span>2 ML Models</span>
            <span>•</span>
            <span>Age-Smart Routing</span>
            <span>•</span>
            <span>Live Estimate</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Quick How-to-Use Roadmap Strip
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="roadmap-wrap">
        <div class="roadmap-label">Quick Guide: How To Use</div>
        <div class="roadmap-grid">
            <div class="roadmap-road"></div>
            <div class="rm-step">
                <div class="rm-node">01</div>
                <div class="rm-title">Personal Info</div>
                <div class="rm-desc">Set age, gender, region and marital status</div>
            </div>
            <div class="rm-step">
                <div class="rm-node white">02</div>
                <div class="rm-title">Income & Plan</div>
                <div class="rm-desc">Add income, family size, job and plan tier</div>
            </div>
            <div class="rm-step">
                <div class="rm-node red">03</div>
                <div class="rm-title">Health Profile</div>
                <div class="rm-desc">Pick BMI, smoking, genetic risk and history</div>
            </div>
            <div class="rm-step">
                <div class="rm-node">04</div>
                <div class="rm-title">Live Estimate</div>
                <div class="rm-desc">Price, risk score and plan tiers update instantly</div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Quick explanations & currency setting"):
    st.markdown(
        """
        - **Age:** Automatically switches between the two loaded ML models (`Age <= 25` vs `Age > 25`).
        - **Annual Income (USD):** Converted internally into the model's original training scale (INR lakhs) before predicting, then converted back to USD for display.
        - **Genetical Risk (0 to 5):** Family or inherited health risk score (`0` = low, `5` = high). Matters most for **age 25 and under**.
        - **Medical History:** Converted dynamically into a **0% to 100% risk score**.
        - **No data saved:** All predictions run purely in memory.
        """
    )
    inr_per_usd = st.number_input(
        "Exchange rate (INR per $1 USD)",
        min_value=1.0,
        max_value=500.0,
        step=0.5,
        value=84.0,
        help="Adjust this rate anytime to change how USD amounts convert to/from the model's original INR scale.",
    )

# ------------------------------------------------------------------
# Categorical Options (Exact Match With Trained Models)
# ------------------------------------------------------------------
categorical_options = {
    "Gender": ["Male", "Female"],
    "Marital Status": ["Unmarried", "Married"],
    "BMI Category": ["Normal", "Obesity", "Overweight", "Underweight"],
    "Smoking Status": ["No Smoking", "Regular", "Occasional"],
    "Employment Status": ["Salaried", "Self-Employed", "Freelancer"],
    "Region": ["Northwest", "Southeast", "Northeast", "Southwest"],
    "Medical History": [
        "No Disease",
        "Diabetes",
        "High blood pressure",
        "Diabetes & High blood pressure",
        "Thyroid",
        "Heart disease",
        "High blood pressure & Heart disease",
        "Diabetes & Thyroid",
        "Diabetes & Heart disease",
    ],
    "Insurance Plan": ["Bronze", "Silver", "Gold"],
}

# ------------------------------------------------------------------
# Step 01: Personal Profile
# ------------------------------------------------------------------
with st.container(border=True):
    st.markdown(
        """
        <div class="step-header">
            <div class="step-num">01</div>
            <div>
                <p class="step-title">Personal & Location</p>
                <p class="step-sub">Basic demographic info (Age determines which ML model runs)</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            step=1,
            value=25,
            help="Age 25 or under uses the Linear Regression model. Over 25 uses tuned XGBoost.",
        )
        region = st.selectbox(
            "Region",
            categorical_options["Region"],
            help="Geographic region of residence.",
        )
    with c2:
        gender = st.selectbox("Gender", categorical_options["Gender"])
        marital_status = st.selectbox("Marital Status", categorical_options["Marital Status"])

st.markdown('<div class="road-connector"><div class="road-connector-line"></div></div>', unsafe_allow_html=True)

# ------------------------------------------------------------------
# Step 02: Income & Plan
# ------------------------------------------------------------------
with st.container(border=True):
    st.markdown(
        """
        <div class="step-header">
            <div class="step-num white">02</div>
            <div>
                <p class="step-title">Income & Coverage Plan</p>
                <p class="step-sub">Financial background, family size, and selected tier</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c3, c4 = st.columns(2)
    with c3:
        income_usd = st.number_input(
            "Annual Income (USD $)",
            min_value=0,
            max_value=230000,
            step=1000,
            value=12000,
            help="Converted internally to INR lakhs using the exchange rate in the guide above.",
        )
        employment_status = st.selectbox(
            "Employment Status",
            categorical_options["Employment Status"],
        )
    with c4:
        number_of_dependants = st.number_input(
            "Number of Dependants",
            min_value=0,
            max_value=20,
            step=1,
            value=0,
            help="Number of family members relying on this income.",
        )
        insurance_plan = st.selectbox(
            "Insurance Plan",
            categorical_options["Insurance Plan"],
            help="Bronze (basic), Silver (mid-tier), or Gold (comprehensive).",
        )

st.markdown('<div class="road-connector"><div class="road-connector-line"></div></div>', unsafe_allow_html=True)

# ------------------------------------------------------------------
# Step 03: Health & Lifestyle
# ------------------------------------------------------------------
with st.container(border=True):
    st.markdown(
        """
        <div class="step-header">
            <div class="step-num red">03</div>
            <div>
                <p class="step-title">Health & Lifestyle</p>
                <p class="step-sub">Key risk signals that strongly affect your final quote</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c5, c6 = st.columns(2)
    with c5:
        bmi_category = st.selectbox("BMI Category", categorical_options["BMI Category"])
        genetical_risk = st.number_input(
            "Genetical Risk (0 to 5)",
            min_value=0,
            max_value=5,
            step=1,
            value=0,
            help="Inherited/family health risk score from 0 (low) to 5 (high). Crucial for Age <= 25.",
        )
    with c6:
        smoking_status = st.selectbox("Smoking Status", categorical_options["Smoking Status"])
        medical_history = st.selectbox(
            "Medical History",
            categorical_options["Medical History"],
            help="Converted into a normalized 0% to 100% risk score for the model.",
        )

st.markdown('<div class="road-connector"><div class="road-connector-line"></div></div>', unsafe_allow_html=True)

# ------------------------------------------------------------------
# Step 04: Live Model Info, Real-Time Prediction & Plan Comparison
# ------------------------------------------------------------------
model_info = get_model_info(age)
income_lakhs = (income_usd * inr_per_usd) / 100_000

base_input = {
    "Age": age,
    "Number of Dependants": number_of_dependants,
    "Income in Lakhs": income_lakhs,
    "Genetical Risk": genetical_risk,
    "Insurance Plan": insurance_plan,
    "Employment Status": employment_status,
    "Gender": gender,
    "Marital Status": marital_status,
    "BMI Category": bmi_category,
    "Smoking Status": smoking_status,
    "Region": region,
    "Medical History": medical_history,
}

# Run live predictions across all 3 tiers for the exact current profile
tier_inr = {
    plan: predict({**base_input, "Insurance Plan": plan})
    for plan in categorical_options["Insurance Plan"]
}
tier_usd = {plan: round(val / inr_per_usd) for plan, val in tier_inr.items()}

prediction_inr = tier_inr[insurance_plan]
prediction_usd = tier_usd[insurance_plan]
monthly_usd = round(prediction_usd / 12)
risk_pct = round(calculate_normalized_risk(medical_history) * 100)
risk_tier = "Low" if risk_pct == 0 else ("Moderate" if risk_pct <= 45 else "High")

# Track change from the previous live quote
delta_html = ""
prev_usd = st.session_state.get("last_prediction_usd")
if prev_usd is not None and prev_usd != prediction_usd:
    diff = prediction_usd - prev_usd
    cls = "delta-up" if diff > 0 else "delta-down"
    sign = "+" if diff > 0 else "-"
    delta_html = f'<span class="delta-chip {cls}">{sign}${abs(diff):,} vs previous</span>'
st.session_state["last_prediction_usd"] = prediction_usd

tier_cards_html = "".join(
    f'<div class="tier-box {"active" if plan == insurance_plan else ""}">'
    f'<div class="tier-name">{plan}{" (Selected)" if plan == insurance_plan else ""}</div>'
    f'<div class="tier-price">${tier_usd[plan]:,} / yr</div>'
    f'</div>'
    for plan in categorical_options["Insurance Plan"]
)

route_reason = (
    f"Loaded <strong>{model_info['estimator_class']}</strong> ({model_info['feature_count']} features) "
    f"for <strong>{model_info['segment']}</strong>."
)

with st.container(border=True):
    st.markdown(
        """
        <div class="step-header">
            <div class="step-num">04</div>
            <div>
                <p class="step-title">Live Estimate</p>
                <p class="step-sub">Updates automatically whenever you change any input above</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="route-pill">
            <span>{route_reason}</span>
            <span class="route-badge">{model_info['friendly_name']}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="result-card">
            <div class="result-top">
                <div class="result-label">Estimated Annual Health Insurance Cost</div>
                <div class="live-dot">Live</div>
            </div>
            <div class="result-price-row">
                <span class="result-price">${prediction_usd:,}</span>
                <span class="result-unit">/ yr</span>
                {delta_html}
            </div>
            <div class="result-grid">
                <div class="result-mini">
                    <div class="result-mini-label">Approx. Monthly</div>
                    <div class="result-mini-val">${monthly_usd:,} / mo</div>
                </div>
                <div class="result-mini">
                    <div class="result-mini-label">Model Used</div>
                    <div class="result-mini-val">{model_info['friendly_name']}</div>
                </div>
                <div class="result-mini">
                    <div class="result-mini-label">Medical Risk Score</div>
                    <div class="result-mini-val">{risk_pct}% ({risk_tier})</div>
                    <div class="risk-track">
                        <div class="risk-fill" style="width: {risk_pct}%;"></div>
                    </div>
                </div>
            </div>
            <div class="tier-label">Same Profile Across Plan Tiers</div>
            <div class="tier-grid">{tier_cards_html}</div>
            <div class="result-note">
                Converted from the model's INR estimate (₹{prediction_inr:,}/yr) at ₹{inr_per_usd:g} = $1 USD. Educational ML estimate only, not an official insurer quote. No inputs are saved.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------------
# Footer
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="app-footer">
        Built with Python, scikit-learn, XGBoost & Streamlit ·
        <a href="https://github.com/zbir99/HEALTHCARE-PREMIUM-PREDICTION" target="_blank">View Source on GitHub</a>
    </div>
    """,
    unsafe_allow_html=True,
)
