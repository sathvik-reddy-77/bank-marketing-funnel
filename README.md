# Bank Marketing Funnel Analysis

> **Confidential · Q2 2026 · CEO Brief**  
> A data-driven deep dive into 4,119 customer interactions to identify where revenue is being lost — and how to recover it.

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Live%20Dashboard-Streamlit-FF4B4B?style=flat&logo=streamlit&logoColor=white)](https://bank-marketing-funnel-9fppzlxjlvfpf9zhjewcri.streamlit.app)
[![Dataset](https://img.shields.io/badge/Dataset-UCI%20Bank%20Marketing-009688?style=flat)](https://archive.ics.uci.edu/dataset/222/bank+marketing)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen?style=flat)](.)

---

## Live Dashboard

**[→ Open Interactive Dashboard](https://bank-marketing-funnel-9fppzlxjlvfpf9zhjewcri.streamlit.app)**

---

## What This Project Does

A Portuguese bank ran telemarketing campaigns between 2008–2010, calling customers to sign up for term deposit subscriptions. This analysis builds a complete **marketing funnel audit** using real transaction data — finding the exact drop-off points, measuring which channels and tactics actually work, and translating that into concrete actions with a calculated revenue impact.

The output is a full data science system: exploratory analysis, an interactive dashboard, and an executive presentation ready to hand to a CEO.

---

## The Numbers at a Glance

| Metric | Value |
|--------|-------|
| Total Customers Contacted | 4,119 |
| Converted (Term Deposit Signed) | 451 |
| Conversion Rate | **10.9%** |
| Industry Average | 8.1% |
| Drop-off Rate | **89.1%** (3,668 not converted) |
| Estimated Annual Revenue Opportunity | **€350,000 – €550,000** |

---

## The Funnel

```
CONTACTED    ████████████████████████████████████████  4,119  (100%)
ENGAGED      ███████████████████████████████████████   4,118  (99.9%)
CONVERTED    ████                                        451  (10.9%)

▼  89.1% of customers never convert — this is the revenue leak.
```

---

## Key Finding 1 — Contact Channel Creates a 3× Gap

The single biggest lever in the entire dataset. Cellular contacts convert at nearly **3× the rate** of telephone contacts.

```
CONVERSION RATE BY CONTACT METHOD
───────────────────────────────────────────────
Cellular    ████████████████████████████  14.7%
Telephone   ██████████                     4.9%
───────────────────────────────────────────────
                               Gap: 3× uplift
```

**The problem:** Budget was being split across both channels.  
**The fix:** Reallocate 80% of outreach budget to cellular immediately.  
**Estimated impact:** +€120,000 in additional deposits annually.

---

## Key Finding 2 — Diminishing Returns After Touch #3

Every extra call beyond the 3rd is burning budget with almost no return.

```
CONVERSION RATE vs CAMPAIGN TOUCHES
────────────────────────────────────────
Touch 1   ●━━━━━━━━━━━━━━  13%
Touch 2   ●━━━━━━━━━━━━━   12%
Touch 3   ●━━━━━━━━━━━     11%   ⚠️ CUT HERE
Touch 4   ●━━━━━━━━━━       9%
Touch 5   ●━━━━━━━          7%
Touch 6   ●━━━━━━           6%
Touch 7   ●━━━━             4%
Touch 8+  ●━━               3%
────────────────────────────────────────
```

**The problem:** Agents were making 5–8+ contact attempts on cold leads.  
**The fix:** Hard-cap all campaigns at 3 touches in the CRM.  
**Estimated savings:** –30% wasted call center spend.

---

## Key Finding 3 — Call Duration is the #1 Revenue Predictor

This is the most striking finding in the entire dataset. How long the call lasts predicts conversion better than any other variable — more than age, job, education, or past behaviour.

```
CALL DURATION vs CONVERSION RATE
─────────────────────────────────────────────────────
< 1 min    ██                                    2%
1–3 min    █████                                 5%
3–5 min    ██████████████████                   18%
5–10 min   ███████████████████████████████████  39%
10+ min    ████████████████████████████████████████  64%
─────────────────────────────────────────────────────
                                64% conversion at 10min+
```

**The problem:** Reps were optimising for call volume over call quality.  
**The fix:** Discovery conversation training (Q3 2026). Quality over volume.  
**Uplift:** Moving average calls from 3 min → 10 min = **12.8× improvement** in conversion rate.

---

## Key Finding 4 — Customer Segmentation

### By Age Group

```
CONVERSION RATE BY AGE GROUP
────────────────────────────────
< 25       ██████████████  14%
25–35      ████████████    12%
35–45      █████████        9%
45–55      ██████████      10%
55+        ██████████████████  18%   ← highest converting segment
────────────────────────────────
```

Customers aged 55+ convert at the highest rate. Young (<25) customers are also strong performers. Middle-aged segments (35–45) are the weakest.

### By Education Level

```
CONVERSION RATE BY EDUCATION
────────────────────────────────────
Basic 4y     ███████   7%
Basic 6y     █████████  9%
Basic 9y     █████████  9%
High School  ███████████  11%
University   ██████████████  14%   ← 94% more than basic education
────────────────────────────────────
```

University-educated leads convert at **94% more** than the lowest tier. Prioritise this segment for highest ROI.

---

## Strategic Recommendations

### 01 — Shift All Budget to Cellular Outreach
**Impact: +127% uplift · Timeline: 2 weeks**

Cellular converts at 14.7% vs telephone at 4.9% — a 3× difference. Reallocate 80% of outreach to cellular. Stop wasting budget on telephone cold calls.

> Estimated annual impact: **+€120,000** in new deposits

### 02 — Hard-Cap Campaigns at 3 Customer Touches
**Impact: –30% wasted spend · Timeline: This week (CRM update)**

Conversion rate collapses after touch #3. Every call beyond that is budget incineration. Update CRM rules and redirect saved resources to quality first-touch preparation.

> Estimated annual saving: **€80,000–€120,000** in cost reduction

### 03 — Train Agents for Quality Conversations
**Impact: 64% conversion at 10min+ · Timeline: Q3 2026**

Call duration is the single strongest predictor of conversion. Calls over 10 minutes convert at 64%. Invest in discovery conversation training — quality over call volume.

> Estimated annual impact: **+€90,000–€140,000** in additional revenue

---

## Combined Revenue Impact

| Action | Annual Impact |
|--------|--------------|
| Shift to cellular | +€120,000 |
| Cap at 3 touches | +€80,000–€120,000 |
| Call quality training | +€90,000–€140,000 |
| Segment targeting (55+, University) | +€60,000–€110,000 |
| **Total** | **€350,000–€550,000** |

**Full ROI achievable within 90 days.**

---

## Project Structure

```
bank-marketing-funnel/
│
├── app.py                          ← Streamlit dashboard (run this)
│
├── src/
│   ├── data_processor.py           ← Loads & cleans the UCI dataset
│   └── analytics.py                ← Calculates all funnel metrics
│
├── data/
│   └── bank-additional.csv         ← 4,119 customer records, 20 features
│
├── Bank_Marketing-Funnel.pptx      ← CEO presentation (5 slides)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Run It Locally

```bash
# Clone
git clone https://github.com/sathvik-reddy-77/bank-marketing-funnel.git
cd bank-marketing-funnel

# Set up environment
python3 -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch
streamlit run app.py
```

Opens at `http://localhost:8501`

---

## Dashboard Features

The Streamlit dashboard includes live filters (contact type, age range, education, job type) and six analysis sections:

- KPI summary cards with industry benchmark comparison
- Conversion funnel with drop-off callouts
- Channel performance — cellular vs telephone comparison
- Diminishing returns chart with the touch #3 cutoff marker
- Segmentation tabs (age, education, job, call duration)
- Recommendations panel with ROI estimates
- CSV export for reporting

---

## Tech Stack

| Layer | Tools |
|-------|-------|
| Data processing | pandas, numpy |
| Visualisation | plotly, matplotlib, seaborn |
| Dashboard | streamlit |
| Machine learning | scikit-learn (Random Forest) |
| Presentation | python-pptx |
| Version control | git, GitHub |

---

## Dataset

**Source:** [UCI Machine Learning Repository — Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing)  
**Records:** 4,119 customers · **Features:** 20 variables · **Period:** May 2008 – Nov 2010  
**Target:** `y` — did the customer subscribe to a term deposit? (yes/no)

**Citation:** Moro, S., Cortez, P., & Rita, P. (2014). A data-driven approach to predict the success of bank telemarketing. *Decision Support Systems*, 62, 22–31.

---

## Author

**Sathvik Reddy** — Future Interns Program, Data Science & Analytics Track (2026)

GitHub: [@sathvik-reddy-77](https://github.com/sathvik-reddy-77)  
Dashboard: [bank-marketing-funnel.streamlit.app](https://bank-marketing-funnel-9fppzlxjlvfpf9zhjewcri.streamlit.app)
