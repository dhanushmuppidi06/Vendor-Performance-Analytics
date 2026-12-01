# Vendor Performance Analytics

An end-to-end data analytics project that studies vendor sales, purchases, inventory, and profitability using Python, SQL, SQLite, and Power BI.

## Project Overview

This project analyzes vendor and brand performance to help businesses make better purchasing and inventory decisions.

It includes:
- Raw data ingestion into SQLite
- SQL-based vendor-level data aggregation
- Data cleaning and exploratory data analysis using Python
- Vendor profitability and inventory metrics
- Power BI dashboard and business reporting

## Project Workflow

Raw CSV files → SQLite database → SQL aggregation → Python data cleaning and EDA → Power BI dashboard → Business insights

## Tech Stack

- Python
- SQL and SQLite
- Pandas and NumPy
- Matplotlib and Seaborn
- Jupyter Notebook
- Power BI
- Git and GitHub

## Repository Structure

```text
Vendor-Performance-Analytics/
│
├── data/                              # Downloaded raw CSV files (not tracked by Git)
├── logs/                              # Execution logs
├── ingestion_db.py                    # Loads CSV files into SQLite
├── get_vendor_summary.py              # Creates vendor summary using SQL
├── Exploratory Data Analysis.ipynb
├── Vendor Performance Analysis.ipynb
├── vendor_sales_summary.csv           # Processed summary dataset
├── vendor_performance.pbix            # Power BI dashboard
├── Vendor Performance Report.pdf
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

The raw dataset is hosted on Kaggle:

**Dataset:** [Vendor Performance Analysis – Kaggle](https://www.kaggle.com/datasets/harshmadhavan/vendor-performance-analysis)

The project uses these six main CSV files:

- `begin_inventory.csv`
- `end_inventory.csv`
- `purchases.csv`
- `purchase_prices.csv`
- `sales.csv`
- `vendor_invoice.csv`

The raw CSV files are not stored in this GitHub repository because of their large size. Download them by following the setup instructions below.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/dhanushmuppidi06/Vendor-Performance-Analytics.git
cd Vendor-Performance-Analytics
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the raw dataset

Create the data directory:

```powershell
New-Item -ItemType Directory -Force data
```

Install the Kaggle CLI:

```bash
python -m pip install kaggle
```

Authenticate with your own Kaggle account. You can use:

```bash
kaggle auth login
```

Alternatively, configure your personal Kaggle API access token as described in the [Kaggle CLI authentication guide](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md#authentication).

Download and extract the dataset into the `data` directory:

```bash
kaggle datasets download -d harshmadhavan/vendor-performance-analysis -p data --unzip
```

After extraction, check that the six required CSV files are present inside `data/`.

**Important:** Never upload your Kaggle API token or credentials to GitHub. Each person must authenticate using their own Kaggle account.

You can also download the dataset from the Kaggle link above using a browser and extract the CSV files into the `data/` directory.

### 5. Create the SQLite database

Run:

```bash
python ingestion_db.py
```

This reads the CSV files from `data/` and creates `inventory.db` with the corresponding tables.

### 6. Generate the vendor summary

Run:

```bash
python get_vendor_summary.py
```

This performs SQL joins and aggregations across the purchase, sales, price, and invoice tables. It then calculates additional metrics, including:

- Gross Profit
- Profit Margin
- Stock Turnover
- Sales-to-Purchase Ratio

The resulting vendor summary is stored in the SQLite database as `vendor_sales_summary`.

### 7. Explore the data

Open and run:

- `Exploratory Data Analysis.ipynb`
- `Vendor Performance Analysis.ipynb`

Make sure the database has been generated before running notebook cells that query it.

### 8. Open the Power BI dashboard

Open `vendor_performance.pbix` using Power BI Desktop.

If Power BI requests a data source that is stored locally, update the source path to the corresponding file on your computer.

## Key Business Metrics

- Total Sales
- Total Purchase Dollars
- Gross Profit
- Profit Margin
- Vendor Contribution
- Inventory Turnover
- Brand Performance

## Business Objectives

- Identify top-performing vendors
- Compare sales and purchase performance
- Understand vendor and brand profitability
- Identify inventory inefficiencies
- Support better purchasing decisions

## Author

**Dhanush Reddy**

GitHub: [dhanushmuppidi06](https://github.com/dhanushmuppidi06)