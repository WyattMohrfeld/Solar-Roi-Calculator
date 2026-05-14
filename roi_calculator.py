import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="Solar ROI Calculator — Mohrfeld Solar",
    page_icon="◎",
    layout="centered"
)

# ─── Design System (matches v6) ───────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500&display=swap');

    :root {
        --black: #080808;
        --white: #f2f0ed;
        --gold: #c8963e;
        --gold-bright: #f5a623;
        --muted: #3a3a3a;
        --mid: #888;
        --border: #1c1c1c;
        --green: #2ecc71;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        font-weight: 300;
        background-color: var(--black) !important;
        color: var(--white);
    }

    /* ── Hero ── */
    .hero-eyebrow {
        font-size: 0.6rem;
        letter-spacing: 0.25em;
        text-transform: uppercase;
        color: var(--gold);
        margin-bottom: 0.6rem;
    }
    .hero-title {
        font-family: 'Bebas Neue', sans-serif;
        font-size: clamp(3rem, 9vw, 5.5rem);
        line-height: 0.9;
        letter-spacing: 0.02em;
        color: var(--white);
        margin-bottom: 0.5rem;
    }
    .hero-subtitle {
        color: var(--mid);
        font-size: 0.88rem;
        font-weight: 300;
        line-height: 1.9;
        max-width: 500px;
        margin-bottom: 2rem;
    }

    /* ── Section headers ── */
    .section-eyebrow {
        font-size: 0.58rem;
        letter-spacing: 0.22em;
        text-transform: uppercase;
        color: var(--gold);
        margin-bottom: 0.3rem;
        margin-top: 0.2rem;
    }
    .section-header {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 2rem;
        letter-spacing: 0.04em;
        color: var(--white);
        margin-top: 0.15rem;
        margin-bottom: 1rem;
        line-height: 1;
    }

    /* ── Dividers ── */
    hr { border: none; border-top: 0.5px solid var(--border) !important; margin: 2rem 0 !important; }

    /* ── Panel / Battery selector cards ── */
    .option-grid { display: flex; flex-direction: column; gap: 0; }
    .option-row {
        display: flex; justify-content: space-between; align-items: center;
        padding: 0.85rem 0;
        border-top: 0.5px solid var(--border);
        cursor: pointer;
    }
    .option-row:last-child { border-bottom: 0.5px solid var(--border); }
    .option-name { color: var(--white); font-size: 0.88rem; font-weight: 400; }
    .option-spec { color: var(--mid); font-size: 0.75rem; font-weight: 300; margin-top: 0.15rem; }
    .option-price { color: var(--gold); font-family: 'Bebas Neue', sans-serif; font-size: 1.1rem; letter-spacing: 0.05em; }

    /* ── Summary stat cards ── */
    .stat-line {
        display: flex; justify-content: space-between; align-items: center;
        padding: 0.85rem 0;
        border-top: 0.5px solid var(--border);
    }
    .stat-line:last-child { border-bottom: 0.5px solid var(--border); }
    .stat-label { color: #aaa; font-size: 0.88rem; font-weight: 300; }
    .stat-value { color: var(--white); font-size: 1rem; font-weight: 500; }
    .stat-value.gold { color: var(--gold-bright); font-family: 'Bebas Neue', sans-serif; font-size: 1.2rem; }
    .stat-value.green { color: var(--green); font-family: 'Bebas Neue', sans-serif; font-size: 1.2rem; }

    /* ── Output big number cards ── */
    .output-card {
        background: #0d0d0d;
        border: 0.5px solid var(--border);
        padding: 1.6rem;
        margin-bottom: 0.6rem;
    }
    .output-card.gold-top { border-top: 1.5px solid var(--gold); }
    .output-card.green-top { border-top: 1.5px solid var(--green); }
    .output-label {
        font-size: 0.58rem;
        text-transform: uppercase;
        letter-spacing: 0.18em;
        color: var(--mid);
        margin-bottom: 0.5rem;
    }
    .output-val {
        font-family: 'Bebas Neue', sans-serif;
        font-size: 3rem;
        line-height: 1;
    }
    .output-val.gold { color: var(--gold-bright); }
    .output-val.green { color: var(--green); }
    .output-val.white { color: var(--white); }
    .output-sub { font-size: 0.75rem; color: var(--mid); margin-top: 0.4rem; font-weight: 300; line-height: 1.6; }
    .output-badge {
        display: inline-block;
        border: 0.5px solid rgba(46,204,113,0.4);
        color: var(--green);
        font-size: 0.6rem;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        padding: 0.2rem 0.65rem;
        margin-top: 0.6rem;
    }

    /* ── Financing toggle ── */
    .fin-label {
        font-size: 0.58rem;
        text-transform: uppercase;
        letter-spacing: 0.18em;
        color: var(--mid);
        margin-bottom: 0.4rem;
    }

    /* ── Buttons ── */
    .stButton > button {
        background: var(--white);
        color: var(--black);
        font-family: 'DM Sans', sans-serif;
        font-weight: 500;
        font-size: 0.7rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        border: none;
        border-radius: 0;
        padding: 0.9rem 2rem;
        width: 100%;
        transition: background 0.2s, color 0.2s;
    }
    .stButton > button:hover { background: var(--gold-bright); color: var(--black); }

    /* ── Inputs / selects / sliders ── */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div {
        background: #0d0d0d !important;
        border: 0.5px solid var(--border) !important;
        border-radius: 0 !important;
        color: var(--white) !important;
        font-family: 'DM Sans', sans-serif !important;
        font-weight: 300 !important;
    }
    .stSelectbox > div > div:focus-within { border-color: var(--gold) !important; }
    label, .stSlider label { color: #aaa !important; font-size: 0.78rem !important; letter-spacing: 0.05em; }
    .stSlider > div > div > div > div { background: var(--gold) !important; }

    /* ── Radio ── */
    .stRadio > div { gap: 1rem; }
    .stRadio label { color: #aaa !important; font-size: 0.82rem !important; }

    /* ── Misc ── */
    .disclaimer { font-size: 0.68rem; color: #3a3a3a; margin-top: 1.4rem; line-height: 1.9; font-weight: 300; }
    .stAlert { border-radius: 0 !important; }
    div[data-testid="stMetric"] { background: #0d0d0d; border: 0.5px solid var(--border); padding: 1rem; }
</style>
""", unsafe_allow_html=True)

# ─── Data: Panel Catalog ───────────────────────────────────────────────────────
PANELS = {
    "Maxeon 6 — 440W": {
        "watts": 440, "efficiency": 0.229, "price_per_panel": 420,
        "degradation": 0.002, "desc": "440W · 22.9% eff · Premium"
    },
    "REC Alpha Pure RX — 430W": {
        "watts": 430, "efficiency": 0.222, "price_per_panel": 370,
        "degradation": 0.0025, "desc": "430W · 22.2% eff · Premium"
    },
    "Qcells Q.TRON BLK-G2+ — 405W": {
        "watts": 405, "efficiency": 0.209, "price_per_panel": 280,
        "degradation": 0.003, "desc": "405W · 20.9% eff · Best Value"
    },
    "Canadian Solar TOPHiKu6 — 420W": {
        "watts": 420, "efficiency": 0.215, "price_per_panel": 300,
        "degradation": 0.003, "desc": "420W · 21.5% eff · Mid-Range"
    },
    "Jinko Tiger Neo — 425W": {
        "watts": 425, "efficiency": 0.218, "price_per_panel": 310,
        "degradation": 0.003, "desc": "425W · 21.8% eff · Mid-Range"
    },
}

# ─── Data: Battery Options ────────────────────────────────────────────────────
BATTERIES = {
    "None": {"kwh": 0, "kw_power": 0, "price": 0, "desc": "No battery storage"},
    "Tesla Powerwall 3 — 13.5 kWh": {
        "kwh": 13.5, "kw_power": 11.5, "price": 11500,
        "desc": "13.5 kWh · 11.5 kW peak · SGIP eligible"
    },
    "Enphase IQ Battery 5P — 5 kWh": {
        "kwh": 5.0, "kw_power": 3.84, "price": 5800,
        "desc": "5 kWh · 3.84 kW · Modular, stackable"
    },
    "Enphase IQ Battery 10T — 10.08 kWh": {
        "kwh": 10.08, "kw_power": 7.68, "price": 10200,
        "desc": "10.08 kWh · 7.68 kW · SGIP eligible"
    },
    "Franklin WH10 — 10 kWh": {
        "kwh": 10.0, "kw_power": 10.0, "price": 9800,
        "desc": "10 kWh · 10 kW peak · Value pick"
    },
    "2× Tesla Powerwall 3 — 27 kWh": {
        "kwh": 27.0, "kw_power": 23.0, "price": 21500,
        "desc": "27 kWh · 23 kW peak · Whole-home backup"
    },
}

# ─── Data: Inverter Options ───────────────────────────────────────────────────
INVERTERS = {
    "Enphase IQ8 Microinverters": {"price_per_kw": 250, "efficiency": 0.975, "desc": "Per-panel optimization · Best for shading"},
    "SolarEdge HD-Wave + Optimizers": {"price_per_kw": 220, "efficiency": 0.990, "desc": "String + optimizers · Great efficiency"},
    "SMA Sunny Boy (String)": {"price_per_kw": 160, "efficiency": 0.970, "desc": "Simple string · Most affordable"},
    "Fronius Primo (String)": {"price_per_kw": 175, "efficiency": 0.972, "desc": "Reliable string · Good warranty"},
}

# ─── State utility rates & sun hours ─────────────────────────────────────────
STATE_DATA = {
    "CA": ("California", 0.255, 5.9), "AZ": ("Arizona", 0.126, 6.5),
    "NV": ("Nevada", 0.120, 6.4), "CO": ("Colorado", 0.128, 5.5),
    "TX": ("Texas", 0.128, 5.7), "FL": ("Florida", 0.129, 5.5),
    "NY": ("New York", 0.208, 4.5), "MA": ("Massachusetts", 0.250, 4.5),
    "NJ": ("New Jersey", 0.171, 4.6), "OR": ("Oregon", 0.117, 4.7),
    "WA": ("Washington", 0.103, 4.3), "HI": ("Hawaii", 0.384, 5.8),
    "CT": ("Connecticut", 0.238, 4.3), "IL": ("Illinois", 0.143, 4.6),
    "GA": ("Georgia", 0.122, 5.2), "NC": ("North Carolina", 0.114, 5.0),
    "VA": ("Virginia", 0.131, 4.7), "PA": ("Pennsylvania", 0.147, 4.5),
    "MI": ("Michigan", 0.175, 4.4), "MN": ("Minnesota", 0.138, 4.7),
    "OH": ("Ohio", 0.138, 4.5), "UT": ("Utah", 0.109, 6.0),
    "NM": ("New Mexico", 0.127, 6.8), "SC": ("South Carolina", 0.124, 5.1),
    "MD": ("Maryland", 0.148, 4.6), "WI": ("Wisconsin", 0.158, 4.5),
    "MO": ("Missouri", 0.115, 4.8), "TN": ("Tennessee", 0.114, 4.8),
    "IN": ("Indiana", 0.129, 4.6), "KY": ("Kentucky", 0.116, 4.6),
    "AL": ("Alabama", 0.137, 4.7), "LA": ("Louisiana", 0.110, 5.1),
    "OK": ("Oklahoma", 0.118, 5.4), "KS": ("Kansas", 0.125, 5.3),
    "IA": ("Iowa", 0.116, 4.7), "AR": ("Arkansas", 0.102, 4.9),
    "MS": ("Mississippi", 0.118, 5.0), "ID": ("Idaho", 0.102, 5.0),
    "MT": ("Montana", 0.120, 5.1), "WY": ("Wyoming", 0.118, 5.2),
    "ND": ("North Dakota", 0.108, 4.7), "SD": ("South Dakota", 0.120, 5.0),
    "NE": ("Nebraska", 0.113, 5.0), "AK": ("Alaska", 0.231, 3.8),
    "ME": ("Maine", 0.228, 4.4), "NH": ("New Hampshire", 0.220, 4.4),
    "VT": ("Vermont", 0.208, 4.4), "RI": ("Rhode Island", 0.240, 4.4),
    "DE": ("Delaware", 0.137, 4.5), "WV": ("West Virginia", 0.122, 4.4),
}

# ─── NEM 3.0 Export Rates ─────────────────────────────────────────────────────
# NEM 3.0 avg avoided cost export rate ~$0.05/kWh vs NEM 2.0 retail ~$0.25/kWh
# Battery shifts export to peak evening hours, earning ~$0.12-0.20/kWh
NEM_EXPORT_RATE_WITHOUT_BATTERY = 0.05   # NEM 3.0 daytime export (low)
NEM_EXPORT_RATE_WITH_BATTERY = 0.16      # battery shifts to peak evening hours
SELF_CONSUMPTION_WITHOUT_BATTERY = 0.70  # 70% self-consumed without battery
SELF_CONSUMPTION_WITH_BATTERY = 0.92     # 92% self-consumed with battery


# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-eyebrow">Mohrfeld Solar · Santa Cruz, CA</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">ROI Calculator</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">Build your full system — panels, battery, inverter, and financing — and see your 25-year return and monthly bill impact side by side.</div>', unsafe_allow_html=True)

st.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — SYSTEM BUILDER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-eyebrow">Step 01</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">System Builder</div>', unsafe_allow_html=True)

# ── Panel Selection ──
st.markdown('<div class="section-eyebrow" style="margin-top:0.5rem;">Solar Panels</div>', unsafe_allow_html=True)
panel_choice = st.selectbox(
    "Panel model",
    list(PANELS.keys()),
    index=2,  # default Qcells
    label_visibility="collapsed"
)
panel = PANELS[panel_choice]
st.markdown(f'<div class="stat-label" style="color:#666;font-size:0.75rem;margin-top:0.3rem;margin-bottom:1rem;">{panel["desc"]}</div>', unsafe_allow_html=True)

num_panels = st.slider("Number of panels", min_value=4, max_value=60, value=20, step=1)
system_kw = round((num_panels * panel["watts"]) / 1000, 2)
panel_cost = num_panels * panel["price_per_panel"]

st.markdown(f"""
<div class="stat-line" style="border-top:0.5px solid var(--border);border-bottom:0.5px solid var(--border);padding:0.7rem 0;">
    <span class="stat-label">System size</span>
    <span class="stat-value gold">{system_kw:.2f} kW &nbsp;·&nbsp; {num_panels} panels</span>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ── Battery Selection ──
st.markdown('<div class="section-eyebrow">Battery Storage</div>', unsafe_allow_html=True)
battery_choice = st.selectbox(
    "Battery model",
    list(BATTERIES.keys()),
    index=1,  # default Powerwall 3
    label_visibility="collapsed"
)
battery = BATTERIES[battery_choice]
if battery["kwh"] > 0:
    st.markdown(f'<div class="stat-label" style="color:#666;font-size:0.75rem;margin-top:0.3rem;margin-bottom:0.5rem;">{battery["desc"]}</div>', unsafe_allow_html=True)

has_battery = battery["kwh"] > 0

st.markdown("---")

# ── Inverter Selection ──
st.markdown('<div class="section-eyebrow">Inverter</div>', unsafe_allow_html=True)
inverter_choice = st.selectbox(
    "Inverter type",
    list(INVERTERS.keys()),
    index=0,
    label_visibility="collapsed"
)
inverter = INVERTERS[inverter_choice]
st.markdown(f'<div class="stat-label" style="color:#666;font-size:0.75rem;margin-top:0.3rem;margin-bottom:0.5rem;">{inverter["desc"]}</div>', unsafe_allow_html=True)
inverter_cost = system_kw * inverter["price_per_kw"]

st.markdown("---")

# ── Installation Cost Override ──
st.markdown('<div class="section-eyebrow">Installation</div>', unsafe_allow_html=True)

mohrfeld_install = system_kw * 2500
st.markdown(f'<div class="stat-label" style="color:#666;font-size:0.75rem;margin-bottom:0.5rem;">Mohrfeld base price: ${mohrfeld_install:,.0f} (${2500}/watt all-in). Adjust if you have a custom quote.</div>', unsafe_allow_html=True)
install_cost_override = st.number_input(
    "Total installed cost ($)",
    min_value=5000,
    max_value=200000,
    value=int(mohrfeld_install + battery["price"]),
    step=500,
    label_visibility="collapsed"
)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — LOCATION & UTILITY
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-eyebrow">Step 02</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">Location & Utility</div>', unsafe_allow_html=True)

col_state, col_bill = st.columns(2)
with col_state:
    state_code = st.selectbox(
        "State",
        list(STATE_DATA.keys()),
        index=list(STATE_DATA.keys()).index("CA"),
    )
with col_bill:
    monthly_bill = st.number_input(
        "Current monthly bill ($)",
        min_value=50,
        max_value=2000,
        value=220,
        step=10,
    )

state_name, utility_rate, sun_hrs = STATE_DATA[state_code]

# NEM 3.0 only applies in CA
is_california = state_code == "CA"
if is_california:
    st.info("California NEM 3.0 detected — export rates modeled at avoided cost (~$0.05/kWh daytime). Battery shifts export to peak hours (~$0.16/kWh), significantly improving returns.")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — INCENTIVES
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-eyebrow">Step 03</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">Incentives</div>', unsafe_allow_html=True)

col_itc, col_sgip = st.columns(2)
with col_itc:
    apply_itc = st.checkbox("30% Federal ITC", value=True)
    st.markdown('<div class="stat-label" style="font-size:0.72rem;color:#555;">Applies to full system cost including battery</div>', unsafe_allow_html=True)
with col_sgip:
    sgip_eligible = has_battery and is_california
    apply_sgip = st.checkbox(
        "California SGIP Rebate",
        value=sgip_eligible,
        disabled=not sgip_eligible
    )
    sgip_note = "~$200/kWh for eligible batteries" if sgip_eligible else "Requires battery + California"
    st.markdown(f'<div class="stat-label" style="font-size:0.72rem;color:#555;">{sgip_note}</div>', unsafe_allow_html=True)

col_nem, col_state_credit = st.columns(2)
with col_nem:
    if is_california:
        nem_mode = st.radio("NEM Mode", ["NEM 3.0 (current)", "NEM 2.0 (grandfathered)"], index=0)
        using_nem2 = "2.0" in nem_mode
    else:
        st.markdown('<div class="stat-label" style="font-size:0.8rem;color:#aaa;">Net metering assumed at retail rate</div>', unsafe_allow_html=True)
        using_nem2 = False
with col_state_credit:
    state_credit = st.number_input(
        "Additional state/local credit ($)",
        min_value=0,
        max_value=20000,
        value=0,
        step=100,
    )

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — FINANCING
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-eyebrow">Step 04</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">Financing</div>', unsafe_allow_html=True)

finance_type = st.radio(
    "Payment method",
    ["Cash Purchase", "Solar Loan"],
    horizontal=True,
    label_visibility="collapsed"
)

loan_rate = 0.0
loan_term = 0
monthly_loan_payment = 0

if finance_type == "Solar Loan":
    col_rate, col_term = st.columns(2)
    with col_rate:
        loan_rate = st.slider("Loan interest rate (%)", min_value=2.0, max_value=12.0, value=5.99, step=0.25) / 100
    with col_term:
        loan_term = st.slider("Loan term (years)", min_value=5, max_value=25, value=12, step=1)

# ═══════════════════════════════════════════════════════════════════════════════
# CALCULATIONS
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")

# ── Cost & Incentives ──
gross_cost = install_cost_override
itc_amount = gross_cost * 0.30 if apply_itc else 0
sgip_amount = battery["kwh"] * 200 if (apply_sgip and sgip_eligible) else 0
net_cost = gross_cost - itc_amount - sgip_amount - state_credit

# ── Production ──
system_efficiency = inverter["efficiency"] * 0.97  # inverter × wiring/temp losses
annual_kwh = system_kw * sun_hrs * 365 * system_efficiency
panel_degradation = panel["degradation"]

# ── NEM / Export modeling ──
if is_california and not using_nem2:
    export_rate = NEM_EXPORT_RATE_WITH_BATTERY if has_battery else NEM_EXPORT_RATE_WITHOUT_BATTERY
    self_consumption = SELF_CONSUMPTION_WITH_BATTERY if has_battery else SELF_CONSUMPTION_WITHOUT_BATTERY
else:
    export_rate = utility_rate  # NEM 2.0 or other states: retail rate export
    self_consumption = SELF_CONSUMPTION_WITH_BATTERY if has_battery else SELF_CONSUMPTION_WITHOUT_BATTERY

exported_pct = 1 - self_consumption

# Year 1 savings
utility_inflation = 0.03
self_consumed_kwh = annual_kwh * self_consumption
exported_kwh = annual_kwh * exported_pct
annual_savings_yr1 = (self_consumed_kwh * utility_rate) + (exported_kwh * export_rate)
monthly_savings_yr1 = annual_savings_yr1 / 12

# Monthly bill after solar
monthly_bill_after = max(monthly_bill - monthly_savings_yr1, 0)

# Loan payment
if finance_type == "Solar Loan" and loan_rate > 0:
    n = loan_term * 12
    r = loan_rate / 12
    monthly_loan_payment = net_cost * (r * (1 + r)**n) / ((1 + r)**n - 1)

# ── 25-year projection ──
years = list(range(0, 26))
cumulative_cash = []
cumulative_loan = []
running_cash = -net_cost
running_loan = 0.0
total_loan_paid = monthly_loan_payment * loan_term * 12 if finance_type == "Solar Loan" else 0

for yr in years:
    if yr == 0:
        cumulative_cash.append(round(running_cash))
        cumulative_loan.append(0)
    else:
        yr_production = annual_kwh * ((1 - panel_degradation) ** yr)
        yr_rate = utility_rate * ((1 + utility_inflation) ** yr)
        yr_export_rate = export_rate * ((1 + utility_inflation) ** yr)
        yr_self = yr_production * self_consumption
        yr_export = yr_production * exported_pct
        yr_savings = (yr_self * yr_rate) + (yr_export * yr_export_rate)
        running_cash += yr_savings
        cumulative_cash.append(round(running_cash))

        if finance_type == "Solar Loan":
            # loan savings = energy savings minus loan payment (until term ends)
            yr_loan_payment = monthly_loan_payment * 12 if yr <= loan_term else 0
            running_loan += yr_savings - yr_loan_payment
            cumulative_loan.append(round(running_loan))

breakeven_yr = next((y for y, v in zip(years, cumulative_cash) if v >= 0), None)
lifetime_savings_25 = cumulative_cash[-1]
total_kwh_25 = sum(
    annual_kwh * ((1 - panel_degradation) ** yr) for yr in range(1, 26)
)
cost_per_kwh = net_cost / total_kwh_25 if total_kwh_25 > 0 else 0

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — SYSTEM SUMMARY
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-eyebrow">Your System</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">Cost Summary</div>', unsafe_allow_html=True)

summary_rows = [
    ("Panels", f"{num_panels}× {panel_choice.split('—')[0].strip()}", f"${panel_cost:,.0f}"),
    ("Battery", battery_choice.split("—")[0].strip() if has_battery else "None", f"${battery['price']:,.0f}" if has_battery else "—"),
    ("Inverter", inverter_choice.split("(")[0].strip(), f"${inverter_cost:,.0f}"),
    ("Installation & Labor", "All-in installed", f"${gross_cost - panel_cost - battery['price'] - inverter_cost:,.0f}"),
]

rows_html = ""
for label, detail, cost in summary_rows:
    rows_html += f"""
    <div class="stat-line">
        <span class="stat-label">{label} <span style="color:#555;font-size:0.72rem;">· {detail}</span></span>
        <span class="stat-value">{cost}</span>
    </div>"""

rows_html += f"""
<div class="stat-line" style="border-top:1px solid #2a2a2a;">
    <span class="stat-label" style="color:var(--white);font-weight:400;">Gross System Cost</span>
    <span class="stat-value" style="font-size:1.1rem;">${gross_cost:,.0f}</span>
</div>
<div class="stat-line">
    <span class="stat-label" style="color:var(--green);">— Federal ITC (30%)</span>
    <span class="stat-value" style="color:var(--green);">−${itc_amount:,.0f}</span>
</div>"""

if sgip_amount > 0:
    rows_html += f"""
<div class="stat-line">
    <span class="stat-label" style="color:var(--green);">— SGIP Rebate</span>
    <span class="stat-value" style="color:var(--green);">−${sgip_amount:,.0f}</span>
</div>"""

if state_credit > 0:
    rows_html += f"""
<div class="stat-line">
    <span class="stat-label" style="color:var(--green);">— State/Local Credit</span>
    <span class="stat-value" style="color:var(--green);">−${state_credit:,.0f}</span>
</div>"""

rows_html += f"""
<div class="stat-line" style="border-top:1px solid #333;">
    <span class="stat-label" style="color:var(--white);font-weight:500;">Net Cost After Incentives</span>
    <span class="stat-value gold" style="font-size:1.3rem;">${net_cost:,.0f}</span>
</div>"""

st.markdown(f'<div class="option-grid">{rows_html}</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6 — DUAL OUTPUT
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-eyebrow">Results</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">25-Year ROI & Monthly Impact</div>', unsafe_allow_html=True)

col_a, col_b = st.columns(2)

with col_a:
    # 25-year ROI card
    roi_pct = (lifetime_savings_25 / net_cost * 100) if net_cost > 0 else 0
    payback_str = f"{breakeven_yr} yrs" if breakeven_yr else "25+ yrs"
    st.markdown(f"""
    <div class="output-card gold-top">
        <div class="output-label">25-Year Net Savings</div>
        <div class="output-val gold">${lifetime_savings_25:,.0f}</div>
        <div class="output-sub">
            After ${net_cost:,.0f} net cost<br>
            Payback: {payback_str} &nbsp;·&nbsp; ROI: {roi_pct:.0f}%
        </div>
        <div class="output-badge">Effective cost: ${cost_per_kwh:.3f}/kWh</div>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    # Monthly bill impact
    bill_reduction_pct = min((monthly_savings_yr1 / monthly_bill * 100), 100) if monthly_bill > 0 else 0
    loan_note = f"<br>Loan payment: ${monthly_loan_payment:,.0f}/mo (yr 1–{loan_term})" if finance_type == "Solar Loan" and monthly_loan_payment > 0 else ""
    net_monthly = monthly_bill_after - monthly_loan_payment if finance_type == "Solar Loan" else monthly_bill_after
    net_monthly_str = f"${abs(net_monthly):,.0f}/mo {'credit' if net_monthly < 0 else ''}" if finance_type == "Solar Loan" else f"${monthly_bill_after:,.0f}/mo"

    st.markdown(f"""
    <div class="output-card green-top">
        <div class="output-label">Monthly Bill — Year 1</div>
        <div class="output-val green">${monthly_savings_yr1:,.0f}<span style="font-size:1.2rem;color:#888;"> saved</span></div>
        <div class="output-sub">
            Was ${monthly_bill:,.0f}/mo → now ${monthly_bill_after:,.0f}/mo<br>
            {bill_reduction_pct:.0f}% of your bill offset{loan_note}
        </div>
        <div class="output-badge">Annual savings yr 1: ${annual_savings_yr1:,.0f}</div>
    </div>
    """, unsafe_allow_html=True)

# ── Additional key stats ──
st.markdown(f"""
<div class="option-grid" style="margin-top:1rem;">
    <div class="stat-line">
        <span class="stat-label">Annual production (yr 1)</span>
        <span class="stat-value">{annual_kwh:,.0f} kWh</span>
    </div>
    <div class="stat-line">
        <span class="stat-label">Self-consumption rate</span>
        <span class="stat-value">{self_consumption*100:.0f}% {"(battery boosted)" if has_battery else ""}</span>
    </div>
    <div class="stat-line">
        <span class="stat-label">Grid export rate applied</span>
        <span class="stat-value">{export_rate*100:.1f}¢/kWh {"(NEM 3.0 peak)" if (is_california and has_battery and not using_nem2) else "(NEM 3.0 daytime)" if (is_california and not has_battery and not using_nem2) else "(retail net metering)"}</span>
    </div>
    <div class="stat-line">
        <span class="stat-label">Utility rate ({state_name})</span>
        <span class="stat-value">{utility_rate*100:.1f}¢/kWh · {sun_hrs} peak sun hrs/day</span>
    </div>
    {"" if finance_type == "Cash Purchase" else f'<div class="stat-line"><span class="stat-label">Monthly loan payment</span><span class="stat-value">${monthly_loan_payment:,.0f}/mo × {loan_term} yrs = ${total_loan_paid:,.0f} total</span></div>'}
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 7 — 25-YEAR CHART
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown('<div class="section-eyebrow">Projection</div>', unsafe_allow_html=True)
st.markdown('<div class="section-header">Cumulative Returns</div>', unsafe_allow_html=True)

fig = go.Figure()

# Shaded zones
loss_x = [y for y, v in zip(years, cumulative_cash) if v <= 0]
loss_y = [v for v in cumulative_cash if v <= 0]
if loss_x:
    fig.add_trace(go.Scatter(
        x=loss_x + loss_x[::-1], y=loss_y + [0] * len(loss_y),
        fill='toself', fillcolor='rgba(231,76,60,0.08)',
        line=dict(width=0), showlegend=False, hoverinfo='skip'
    ))

gain_x = [y for y, v in zip(years, cumulative_cash) if v >= 0]
gain_y = [v for v in cumulative_cash if v >= 0]
if gain_x:
    fig.add_trace(go.Scatter(
        x=gain_x + gain_x[::-1], y=gain_y + [0] * len(gain_y),
        fill='toself', fillcolor='rgba(46,204,113,0.08)',
        line=dict(width=0), showlegend=False, hoverinfo='skip'
    ))

# Cash purchase line
fig.add_trace(go.Scatter(
    x=years, y=cumulative_cash,
    mode='lines', name='Cash purchase',
    line=dict(color='#f5a623', width=2.5),
    hovertemplate='Year %{x} · Cash: <b>%{customdata}</b><extra></extra>',
    customdata=[f"${v:,.0f}" if v >= 0 else f"-${abs(v):,.0f}" for v in cumulative_cash]
))

# Loan line (if applicable)
if finance_type == "Solar Loan" and any(cumulative_loan):
    fig.add_trace(go.Scatter(
        x=years, y=cumulative_loan,
        mode='lines', name='With loan',
        line=dict(color='#2ecc71', width=2, dash='dot'),
        hovertemplate='Year %{x} · Loan: <b>%{customdata}</b><extra></extra>',
        customdata=[f"${v:,.0f}" if v >= 0 else f"-${abs(v):,.0f}" for v in cumulative_loan]
    ))

fig.add_hline(y=0, line_dash='dash', line_color='#333', line_width=1)

if breakeven_yr:
    fig.add_vline(x=breakeven_yr, line_dash='dot', line_color='#2ecc71', line_width=1.5)
    fig.add_annotation(
        x=breakeven_yr, y=max(cumulative_cash) * 0.8,
        text=f"Break-even<br>Year {breakeven_yr}",
        showarrow=False,
        font=dict(color='#2ecc71', size=11),
        bgcolor='rgba(0,20,10,0.8)',
        borderpad=5,
    )

fig.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='#080808',
    font=dict(family='DM Sans', color='#888', size=11),
    margin=dict(l=10, r=10, t=10, b=10),
    height=340,
    xaxis=dict(title='Year', gridcolor='#1c1c1c', tickmode='linear', dtick=5, color='#3a3a3a'),
    yaxis=dict(title='Cumulative return ($)', gridcolor='#1c1c1c', color='#3a3a3a', tickprefix='$', tickformat=',.0f'),
    legend=dict(font=dict(color='#888', size=10), bgcolor='rgba(0,0,0,0)', x=0.02, y=0.98),
    hovermode='x unified',
)

st.plotly_chart(fig, use_container_width=True)

# ─── Disclaimer ───────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="disclaimer">
    Estimates based on {state_name} avg utility rate ({utility_rate*100:.1f}¢/kWh), {sun_hrs} peak sun hrs/day,
    {panel_degradation*100:.1f}%/yr panel degradation, 3%/yr utility inflation, and {system_efficiency*100:.1f}% system efficiency.
    NEM 3.0 export modeled at {export_rate*100:.1f}¢/kWh {"(battery-shifted evening peak)" if has_battery and is_california and not (using_nem2 if is_california else False) else "(daytime avoided cost)"}.
    SGIP rebate at ~$200/kWh subject to program availability and waitlist.
    Federal ITC requires tax liability. Actual results vary by roof orientation, shading, local tariffs, and installer.
    This is an estimate — not a quote.
</div>
""", unsafe_allow_html=True)
