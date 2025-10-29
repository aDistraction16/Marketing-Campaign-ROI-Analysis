# Marketing Campaign ROI Analysis Project

A comprehensive data analysis project demonstrating end-to-end marketing analytics, from data cleaning to executive reporting. This project showcases real-world data science techniques applied to a simulated marketing attribution problem.

## 📋 Project Overview

This project analyzes marketing campaign performance across multiple channels (Google, Social Media, Email, Direct) to calculate Return on Ad Spend (ROAS) and identify optimization opportunities. The analysis reveals a critical attribution gap that's common in real marketing analytics.

**Key Finding:** While channels appear highly profitable (4-7x ROAS), individual campaigns show losses (<1x ROAS), highlighting the importance of proper attribution tracking in marketing analytics.

## 🎯 Learning Objectives

This is a **hypothetical business scenario** created for educational purposes to demonstrate:

- **Data Cleaning & Standardization**: Handling messy, real-world data formats
- **Database Integration**: Combining SQL and CSV data sources
- **Marketing Analytics**: ROAS calculations, attribution analysis
- **Data Quality Assessment**: Identifying and diagnosing data gaps
- **Executive Reporting**: Pyramid Principle communication structure
- **Python Data Science Stack**: pandas, SQLite, matplotlib, seaborn

## 📁 Project Structure

```
Marketing Campaign ROI Analysis/
├── .venv/                              # Python virtual environment
├── data/
│   ├── 00_raw/
│   │   ├── campaign_costs.xlsx          # Generated simulation data
│   │   └── raw_funnel_data.csv         # Kaggle dataset (source below)
│   ├── 01_cleaned/
│   │   └── cleaned_campaign_costs.csv  # Processed campaign data
│   └── database/
│       └── company_data.db             # SQLite database with web traffic
├── notebooks/
│   ├── 01_initial_inspection_data_cleaning.ipynb  # Data cleaning process
│   └── 02_analysis_and_merging.ipynb              # ROI analysis & insights
├── outputs/
│   └── REPORT.md                       # Executive summary report
├── scripts/
│   ├── database_setup.py               # Script to set up SQLite database
│   └── messy_data_generator.py         # Script to generate campaign costs
├── README.md                           # This file
└── WORKFLOW.md                         # Project workflow documentation
```

## 📊 Data Sources

### Primary Dataset: Web Traffic & Revenue
- **Source**: Kaggle dataset (marketing funnel data)
- **File**: `raw_funnel_data.csv`
- **Content**: Customer web traffic, conversion events, and revenue data
- **Note**: This represents realistic e-commerce behavior patterns

### Simulation Dataset: Campaign Costs
- **Source**: Generated using `messy_data_generator.py`
- **File**: `campaign_costs.xlsx`
- **Content**: Daily advertising costs across channels and campaigns
- **Purpose**: Simulates typical marketing data quality issues:
  - Inconsistent date formats
  - Varying channel naming conventions
  - Mixed currency representations
  - Incomplete attribution data

## 🔧 Technologies Used

- **Python 3.x**
  - `pandas` - Data manipulation and analysis
  - `numpy` - Numerical computing
  - `sqlite3` - Database operations
  - `matplotlib` & `seaborn` - Data visualization
- **Jupyter Notebooks** - Interactive analysis environment
- **SQLite** - Lightweight database for revenue data
- **Excel/CSV** - Data storage and exchange formats

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn openpyxl sqlite3
```

### Running the Analysis

1. **Generate Sample Data** (optional - data already provided):
   ```bash
   python messy_data_generator.py
   ```

2. **Data Cleaning & Exploration**:
   - Open `notebooks/01_initial_inspection_data_cleaning.ipynb`
   - Run all cells to clean and standardize the campaign cost data

3. **ROI Analysis**:
   - Open `notebooks/02_analysis_and_merging.ipynb`
   - Execute the analysis to merge revenue and cost data
   - Generate ROAS calculations and visualizations

4. **Review Findings**:
   - Read the executive report in `outputs/REPORT.md`
   - Understand the attribution challenges and recommendations

## 🎓 Key Learning Outcomes

### Data Engineering Skills
- **Data Cleaning**: Handle inconsistent formats, missing values, and standardization
- **Data Integration**: Merge multiple data sources with different structures
- **Quality Assessment**: Identify and quantify data quality issues

### Marketing Analytics Skills
- **ROAS Calculation**: Understand Return on Ad Spend metrics
- **Attribution Analysis**: Recognize attribution gaps and their business impact
- **Channel Performance**: Compare effectiveness across marketing channels
- **Campaign Optimization**: Identify underperforming campaigns for budget reallocation

### Business Intelligence Skills
- **Executive Reporting**: Structure findings using the Pyramid Principle
- **Data Storytelling**: Translate technical analysis into business insights
- **Actionable Recommendations**: Provide specific, prioritized next steps

## 📈 Business Problem (Hypothetical)

**Scenario**: A growing e-commerce company has been investing heavily in digital marketing across multiple channels. Despite strong overall revenue growth, the marketing team lacks visibility into campaign-level performance. Leadership needs to understand:

1. Which marketing channels deliver the best ROI?
2. Which specific campaigns should be scaled or paused?
3. How can attribution tracking be improved?

**Challenge**: Marketing data exists in multiple systems with inconsistent formats, making accurate ROI calculation difficult.

**Solution**: This project demonstrates how to clean, integrate, and analyze marketing data to provide clear, actionable insights for business decision-making.

## 🔍 Key Insights Discovered

- **Attribution Gap**: 85% of revenue cannot be traced to specific campaigns
- **Channel vs Campaign Discrepancy**: Channels show 4-7x ROAS while campaigns show <1x ROAS
- **Data Quality Impact**: Poor attribution masking true campaign performance
- **Immediate Actions**: 3 campaigns need immediate pausing to stop losses
- **Infrastructure Need**: Marketing attribution system requires major overhaul


*This project demonstrates practical data science skills while highlighting common challenges in marketing attribution and the importance of data quality in business intelligence.*