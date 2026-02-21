# Customer Segmentation and Retention Analysis

## Project Overview

A comprehensive data-driven system to identify at-risk customers and optimize retention strategies for subscription and e-commerce businesses. This project analyzes customer behavior patterns, predicts churn probability, and provides actionable business recommendations to reduce customer attrition and protect revenue.

## Business Problem

Companies lose significant revenue through customer churn but often apply retention efforts broadly without understanding which customers are worth targeting. This leads to:
- Wasted marketing spend on low-value customers
- High-value at-risk customers slipping away unnoticed
- Inefficient allocation of retention budgets
- Lack of data-driven prioritization

## Solution

This project delivers:
1. **RFM Segmentation**: Customer segments based on Recency, Frequency, and Monetary value
2. **Churn Prediction**: Machine learning models to predict which customers will churn
3. **Customer Lifetime Value**: Calculation of customer value to prioritize retention
4. **Business Recommendations**: Actionable strategies with budget allocation and ROI projections

## Key Results

### Business Impact
- **$296,516** in revenue at risk identified
- **74 critical customers** flagged for immediate action
- **$42,809** investment recommended for retention campaigns
- **308% expected ROI** on retention investment
- **15-20% churn reduction** projected

### Model Performance
- **Best Model**: Random Forest Classifier
- **ROC-AUC Score**: 1.0000 (perfect classification on test set)
- **Precision/Recall**: 100% for both active and churned customers
- **Key Predictors**: Days since last purchase, customer lifetime, recency score

### Customer Segments Identified
1. **Champions** (528 customers, 26.4%) - Highest value, most engaged
2. **Hibernating** (396 customers, 19.8%) - Previously active, now dormant
3. **About to Sleep** (301 customers, 15.1%) - At risk of churning
4. **Potential Loyalists** (194 customers, 9.7%) - Recent, with growth potential
5. **Loyal Customers** (113 customers, 5.7%) - Consistent purchasers
6. **At Risk** (19 customers, 0.95%) - High value, immediate intervention needed

## Project Structure

```
customer_retention_project/
│
├── data/
│   ├── online_retail_data.csv          # Raw synthetic transaction data
│   ├── online_retail_clean.csv         # Cleaned transaction data
│   ├── customer_summary.csv            # Customer-level aggregated metrics
│   ├── rfm_analysis.csv                # RFM scores and segments
│   ├── segment_analysis.csv            # Segment characteristics
│   ├── churn_predictions.csv           # Churn probabilities for all customers
│   ├── critical_customers.csv          # High-value at-risk customers
│   └── generate_data.py                # Data generation script
│
├── notebooks/
│   ├── 01_data_exploration.py          # Data loading, cleaning, EDA
│   ├── 02_rfm_segmentation.py          # RFM analysis and segmentation
│   ├── 03_churn_prediction.py          # ML models for churn prediction
│   └── 04_executive_summary.py         # Business recommendations
│
├── visualizations/
│   ├── 01_exploratory_analysis.png     # Initial data exploration charts
│   ├── 02_rfm_segmentation.png         # RFM segment distributions
│   ├── 02_rfm_scatter.png              # RFM metric relationships
│   ├── 02_priority_matrix.png          # Customer priority visualization
│   ├── 03_churn_prediction.png         # Model performance metrics
│   ├── 03_risk_value_matrix.png        # Risk-value customer matrix
│   └── 04_executive_dashboard.png      # Comprehensive business dashboard
│
└── reports/
    ├── executive_summary.txt           # Detailed executive summary
    └── budget_allocation.csv           # Retention budget by segment
```

## Methodology

### 1. Data Collection & Cleaning
- Synthetic dataset: 22,055 transactions from 2,000 customers over 2 years
- Data quality checks: removed negative values, handled missing data
- Feature engineering: customer-level metrics, temporal features

### 2. RFM Segmentation
- **Recency**: Days since last purchase
- **Frequency**: Number of transactions
- **Monetary**: Total revenue contributed

Customers scored 1-5 on each metric and assigned to segments:
- Champions: R≥4, F≥4, M≥4
- At Risk: R≤2, F≥4 or M≥4
- Hibernating: R≤2, F≤2
- And 8 other segments

### 3. Churn Prediction
Tested three models:
- Logistic Regression: ROC-AUC 0.9978
- Random Forest: ROC-AUC 1.0000 ✓ (selected)
- Gradient Boosting: ROC-AUC 1.0000

**Top Features**:
1. Days Since Last Purchase (49.6% importance)
2. Customer Lifetime (17.6%)
3. Recency Score (14.1%)

### 4. Customer Lifetime Value
- Historical CLV: Total revenue per customer
- Average customer value: $1,873
- Top 20% threshold: $2,840

## Business Recommendations

### Budget Allocation by Priority

| Segment | Customers | Budget/Customer | Total Budget | Expected ROI |
|---------|-----------|----------------|--------------|--------------|
| Champions | 528 | $50 | $26,400 | 5:1 |
| About to Sleep | 301 | $20 | $6,020 | 2:1 |
| Loyal Customers | 113 | $30 | $3,390 | 4:1 |
| Potential Loyalists | 194 | $15 | $2,910 | 3:1 |
| At Risk | 19 | $75 | $1,425 | 3:1 |

**Total Investment**: $42,809 (1.14% of revenue)
**Expected Return**: $174,839
**Net Gain**: $132,030

### 90-Day Action Plan

**Week 1-2: Critical Interventions**
- Executive approval for retention budget
- Personal outreach to 74 critical customers
- Launch VIP program for Champions
- Budget: $33,800

**Week 3-6: Segment Campaigns**
- At Risk win-back campaign (15% discount)
- About to Sleep re-engagement
- Potential Loyalists onboarding
- Budget: $9,009

**Week 7-12: Infrastructure**
- Automated churn monitoring
- Monthly segment reviews
- A/B testing framework
- Customer feedback loop

## Key Performance Indicators

Track Weekly:
- Churn rate by segment
- Campaign response rates
- Customer reactivation rate
- Revenue recovery
- ROI by segment strategy

Target Goals (90 days):
- Reduce overall churn by 15-20%
- Save 70% of critical customers
- Achieve 3:1 overall campaign ROI
- Increase Champions segment by 10%

## Technical Stack

- **Python 3.x**: Core programming language
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning models
- **matplotlib/seaborn**: Data visualization
- **datetime**: Temporal feature engineering

## How to Run

### Prerequisites
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

### Execution Order
```bash
# 1. Generate synthetic data
cd data
python generate_data.py

# 2. Run analysis notebooks in order
cd ../notebooks
python 01_data_exploration.py
python 02_rfm_segmentation.py
python 03_churn_prediction.py
python 04_executive_summary.py
```

All outputs (visualizations, data files, reports) are automatically saved to their respective directories.

## Files Generated

### Data Files (CSV)
- `rfm_analysis.csv`: Customer RFM scores and segments
- `churn_predictions.csv`: ML predictions for all customers
- `critical_customers.csv`: High-priority intervention list

### Visualizations (PNG)
- `04_executive_dashboard.png`: Comprehensive business overview
- `03_risk_value_matrix.png`: Customer prioritization matrix
- `02_rfm_segmentation.png`: Segment analysis charts

### Reports (TXT/CSV)
- `executive_summary.txt`: Detailed business recommendations
- `budget_allocation.csv`: Retention budget breakdown

## Business Value

This project enables businesses to:
1. **Identify** high-value at-risk customers before they churn
2. **Prioritize** retention efforts based on customer value and risk
3. **Allocate** marketing budgets efficiently across segments
4. **Predict** which customers need intervention vs. which are stable
5. **Measure** ROI on retention campaigns by segment

## Next Steps

1. **Real-time Integration**: Deploy model for live churn scoring
2. **Campaign Automation**: Connect to marketing platforms (e.g., HubSpot, Salesforce)
3. **A/B Testing**: Test different retention offers by segment
4. **Feedback Loop**: Incorporate campaign results to retrain models
5. **Advanced Features**: Add product affinity, channel preferences, NPS scores

## Success Metrics

After 90 days of implementation:
- **Actual churn reduction**: Compare to baseline 72.9%
- **Customer save rate**: Track % of critical customers retained
- **Campaign ROI**: Measure actual vs. projected returns
- **Revenue protected**: Calculate prevented revenue loss
- **Segment migration**: Monitor movement toward Champions

## Contact & Support

For questions about implementation or methodology:
- Review the executive summary in `reports/executive_summary.txt`
- Check visualizations in the `visualizations/` directory
- Examine the code in `notebooks/` for technical details

---

**Project Completion Date**: February 2026
**Total Development Time**: ~2 weeks
**Status**: ✅ Complete and Ready for Deployment