# 📊 Vendor Performance Analytics Dashboard

## 📌 Project Overview

The Vendor Performance Analytics Dashboard is an end-to-end data analytics project that analyzes vendor performance, inventory, sales, and profitability to help businesses make better purchasing and inventory decisions.

The project follows a complete analytics workflow starting from raw business data, SQL-based data processing, Python-based exploratory data analysis, and finally Power BI dashboard development for interactive business reporting.

---

## 🎯 Business Problem

Retail companies purchase products from multiple vendors and sell them to customers. Poor vendor selection, inefficient inventory management, and lack of profitability analysis can negatively impact business performance.

This project helps answer important business questions such as:

- Which vendors contribute the highest sales?
- Which vendors generate the highest gross profit?
- Which brands are underperforming?
- Does bulk purchasing improve profitability?
- How efficiently is inventory being utilized?
- Which vendors should receive more purchase orders?

---

# 🏗 Project Workflow

Raw CSV Files

↓

SQLite Database

↓

SQL Data Extraction & Aggregation

↓

Python

↓

Exploratory Data Analysis (EDA)

↓

Data Cleaning & Business Analysis

↓

Power BI Dashboard

↓

Business Insights & Reporting

---

# 📂 Project Structure

```
Vendor-Performance-Analytics/

│
├── ingestion_db.py                  # Loads CSV files into SQLite database
├── get_vendor_summary.py            # SQL aggregation and summary generation
├── Exploratory Data Analysis.ipynb  # Data exploration and cleaning
├── Vendor Performance Analysis.ipynb
├── vendor_sales_summary.csv         # Processed dataset
├── vendor_performance.pbix          # Power BI Dashboard
├── Vendor Performance Report.pdf
└── README.md
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Data Processing |
| SQLite | Local Relational Database |
| SQL | Data Extraction & Aggregation |
| Pandas | Data Cleaning & Manipulation |
| NumPy | Numerical Operations |
| Jupyter Notebook | Exploratory Data Analysis |
| Power BI | Dashboard Development |
| Git | Version Control |
| GitHub | Project Hosting |

---

# 📊 Dataset

The project works on retail business datasets including:

- Beginning Inventory
- Ending Inventory
- Purchases
- Purchase Prices
- Vendor Invoices
- Sales

---

# 🔍 Data Processing

The project follows these steps:

### 1. Data Ingestion

- Import raw CSV files
- Load data into SQLite database
- Validate tables

---

### 2. SQL Processing

- Explore datasets
- Join multiple tables
- Aggregate vendor-level information
- Generate summary table

---

### 3. Exploratory Data Analysis

Performed using Python.

Tasks include:

- Missing value analysis
- Duplicate detection
- Data type validation
- Outlier detection
- Summary statistics
- Distribution analysis

---

### 4. Data Cleaning

- Handle missing values
- Remove duplicate records
- Standardize column names
- Convert data types
- Prepare analytical dataset

---

### 5. Business Analysis

The project evaluates:

- Vendor Performance
- Gross Profit
- Sales Performance
- Purchase Contribution
- Inventory Turnover
- Brand Performance

---

### 6. Dashboard Development

Interactive Power BI dashboard including:

- KPI Cards
- Sales Trends
- Vendor Comparison
- Profit Analysis
- Inventory Analysis
- Filters & Slicers

---

# 📈 Key Performance Indicators (KPIs)

- Total Sales
- Total Purchase Cost
- Gross Profit
- Profit Margin
- Vendor Contribution
- Inventory Value
- Inventory Turnover
- Top Vendors
- Underperforming Brands

---

# 💼 Business Insights

The dashboard enables management to:

- Identify top-performing vendors
- Detect low-performing brands
- Optimize purchasing strategy
- Reduce inventory holding costs
- Improve profitability
- Support data-driven decision making

---

# 🚀 How to Run

### Clone Repository

```bash
git clone https://github.com/dhanushmuppidi06/Vendor-Performance-Analytics.git
```

### Navigate

```bash
cd Vendor-Performance-Analytics
```

### Install Dependencies

```bash
pip install pandas numpy matplotlib jupyter
```

### Execute

1. Run `ingestion_db.py`
2. Run `get_vendor_summary.py`
3. Open `Exploratory Data Analysis.ipynb`
4. Open `Vendor Performance Analysis.ipynb`
5. Open `vendor_performance.pbix`

---

# 📷 Dashboard Preview

> Add screenshots of your Power BI dashboard here.

Example:

```
dashboard.png
```

```markdown
![Dashboard](images/dashboard.png)
```

---

# 📚 Skills Demonstrated

- SQL
- Python
- SQLite
- Pandas
- NumPy
- Data Cleaning
- Exploratory Data Analysis
- Business Analytics
- Power BI
- Data Visualization
- ETL Workflow

---

# 🔮 Future Improvements

- Automated ETL pipeline
- Demand forecasting using Machine Learning
- Predictive dashboards
- Cloud database integration
- Scheduled Power BI refresh
- Real-time reporting

---

# 👨‍💻 Author

**Dhanush Reddy**

GitHub: https://github.com/dhanushmuppidi06

LinkedIn: *(Add your LinkedIn profile here)*

---

# ⭐ If you found this project useful, please consider giving it a star!
