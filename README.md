# Brazilian E-Commerce Data Engineering Pipeline (Olist Dataset)

An end-to-end data engineering project that processes the public Olist Brazilian E-Commerce dataset using **Python, Pandas, SQL, and Google BigQuery**, following the **Medallion Architecture**.

## 🏗️ Project Architecture

This project follows a three-layer data architecture to improve data quality, traceability, and analytical usability.

### 1. Bronze Layer – Raw Data Ingestion

- Ingests CSV files from the `raw_data/` directory into Google BigQuery.
- Preserves source records during ingestion.
- Standardizes column names for BigQuery compatibility by replacing periods (`.`) with underscores (`_`).
- Uses `if_exists='replace'` to replace destination tables during full refreshes, avoiding duplicate data from repeated ingestion of static source files.
- Prints the source filename and row count after each successful load.

### 2. Silver Layer – Data Cleaning and Transformation

- Cleans and standardizes raw data using SQL in BigQuery.
- Handles missing and invalid values.
- Standardizes text fields and column values.
- Removes duplicate records where appropriate.
- Converts timestamp fields into appropriate data types.
- Preserves product records while converting missing, zero, or negative physical measurements to NULL.

### 3. Gold Layer – Business-Ready Data

Creates analytical tables for business reporting and insights, including:

- Monthly revenue, order volume, and unique customer summaries.
- Product category revenue and associated order review performance.
- State-wise order volume and delivery performance, including on-time and late delivery metrics.
- Seller geolocation enrichment using ZIP code prefixes.
- Revenue and seller performance analysis by seller state.

## 🛠️ Tech Stack

- **Programming Language:** Python 3.14
- **Data Processing:** Pandas
- **Python Libraries:** pandas-gbq
- **Python Standard Libraries:** os, glob
- **Cloud Data Warehouse:** Google BigQuery
- **Query Language:** SQL
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
Brazilian-E-Commerce-Public-Dataset/
│
├── raw_data/
│   ├── olist_customers_dataset.csv
│   ├── olist_geolocation_dataset.csv
│   ├── olist_order_items_dataset.csv
│   ├── olist_order_payments_dataset.csv
│   ├── olist_order_reviews_dataset.csv
│   ├── olist_orders_dataset.csv
│   ├── olist_products_dataset.csv
│   ├── olist_sellers_dataset.csv
│   └── product_category_name_translation.csv
│
├── bronze_layer.py
├── silver_layer.sql
├── gold_queries.sql
├── config.example.py
├── requirements.txt
├── .gitignore
└── README.md
```

The local `config.py` file is created from `config.example.py` and excluded from GitHub because it contains project-specific settings.

## ⚙️ Setup and Installation

### Prerequisites

- Python 3.14
- A Google Cloud account with a BigQuery project
- BigQuery API enabled
- Required BigQuery permissions
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/tanvir1396-byte/Brazilian-E-Commerce-Public-Dataset.git

cd Brazilian-E-Commerce-Public-Dataset
```

### 2. Prepare the Source Data

The Olist CSV source files are included in the repository inside the `raw_data/` directory.

No additional download is required. The Bronze ingestion script reads the CSV files directly from this directory.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Project

Create a local copy of the example configuration file.

On Windows:

```bash
copy config.example.py config.py
```

Open `config.py` and update the Google Cloud project ID with your own project ID.

The configuration uses a relative path based on the project directory to locate the `raw_data/` folder.

The example configuration contains:

```python
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_folder = os.path.join(BASE_DIR, 'raw_data')
os.makedirs(csv_folder, exist_ok=True)

project_name = 'your-google-cloud-project-id'
dataset_name = 'Bronze_dataset_Brazilian_ecommerce'
```

Do not upload your local `config.py` file to GitHub.

### 5. Create BigQuery Datasets

Before running the pipeline for the first time, create the following three datasets in your selected Google Cloud project:

- `Bronze_dataset_Brazilian_ecommerce`
- `silver_dataset_Brazilian_ecommerce`
- `gold_dataset_Brazilian_ecommerce`

Use these exact dataset names, including capitalization.

### 6. Authenticate with Google Cloud

The pipeline uses Google authentication through `pandas-gbq`.

Run the Bronze ingestion script:

```bash
python bronze_layer.py
```

On the first run, the authentication process may provide a Google authorization URL. Open the URL in your browser, sign in with the Google account that has the required BigQuery permissions, and authorize access.

After successful authentication, saved credentials can generally be reused for subsequent executions.

Google Cloud CLI and Application Default Credentials are alternative authentication options if configured for your environment.

## 🚀 Pipeline Execution

Run the pipeline in the following order:

1. **Bronze Layer:** Execute `bronze_layer.py` to ingest the source CSV files into BigQuery.
2. **Silver Layer:** Execute `silver_layer.sql` in the BigQuery SQL editor to clean and transform the Bronze tables.
3. **Gold Layer:** Execute `gold_queries.sql` to create business-ready analytical tables.

**Important:**

- The Bronze ingestion script uses `if_exists='replace'`. Running it again replaces the corresponding destination tables with the source CSV data.
- The Silver and Gold SQL scripts use `CREATE OR REPLACE TABLE`, allowing existing tables to be refreshed when the scripts are executed again.
- The SQL scripts use `dataset.table` references without hardcoding the Google Cloud project ID. Select the correct project in the BigQuery SQL editor before executing them.

## 🔍 Data Quality Validation

The project includes SQL-based validation checks to verify data integrity, transformation results, and analytical consistency.

Selected validation results:

- **Products:** Retained 32,951 unique product records in the Silver layer.
- **Seller Geolocation:** Successfully matched 3,088 out of 3,095 sellers with geographical coordinates, achieving approximately 99.77% coverage.
- **Revenue Reconciliation:** Gold product category revenue matched the independently calculated source-based total of **R$15,843,553.24**.
- **Monthly Revenue:** Independently recalculated monthly order counts, revenue, and unique customer counts matched the Gold layer results across all 22 months.
- **State-Wise Performance:** Analyzed 96,477 delivered orders across 27 Brazilian states.
- **Seller State Revenue:** Gold revenue by seller state reconciled with Silver order items revenue, with a difference of **R$0.00**.
- **Seller Records:** All 3,095 unique sellers were retained in the seller geolocation analysis.

## 📊 Project Outcomes

This project demonstrates an end-to-end data engineering workflow using Python, Pandas, SQL, and Google BigQuery.

Key outcomes include:

- Built a three-layer data pipeline using the Medallion Architecture.
- Ingested raw e-commerce CSV datasets into BigQuery.
- Cleaned and transformed data using SQL.
- Created business-ready analytical tables in the Gold layer.
- Implemented data quality checks and revenue reconciliation.
- Enriched seller records with geographical coordinates.
- Developed analytical datasets for revenue, product categories, delivery performance, and seller-state analysis.

## 📈 Key Business Insights

### 1. Top 5 Product Categories by Revenue

The following table shows the five highest-revenue product categories based on item price and freight value.

| Rank | Product Category | Revenue (R$) |
|---:|---|---:|
| 1 | Health & Beauty | 1,441,248.07 |
| 2 | Watches & Gifts | 1,305,541.61 |
| 3 | Bed Bath Table | 1,240,555.30 |
| 4 | Sports & Leisure | 1,156,656.48 |
| 5 | Computers & Accessories | 1,059,272.40 |

**Key Finding:** Health & Beauty generated the highest revenue among all product categories, followed by Watches & Gifts and Bed Bath Table.

### 2. Monthly Revenue Trends

Monthly payment revenue analysis covered 22 months.

- **Highest Revenue Month:** November 2017 — **R$1,153,528.05**.
- **Lowest Revenue Month:** December 2016 — **R$19.62**.

**Key Finding:** November 2017 recorded the highest monthly payment revenue, while December 2016 recorded the lowest. December 2016 represents the opening of the available order stream.

### 3. State-Wise Delivery Performance

Delivery performance was analyzed across 27 Brazilian states.

- **Total Delivered Orders:** 96,477.
- **Highest Order Volume:** São Paulo (SP), with 40,495 orders.
- **Second Highest:** Rio de Janeiro (RJ), with 12,353 orders.
- **Third Highest:** Minas Gerais (MG), with 11,355 orders.
- **Highest On-Time Delivery Rate:** Rondônia (RO), at 97.12%.
- **Lowest On-Time Delivery Rate:** Alagoas (AL), at 76.07%.
- **Shortest Average Delivery Time:** São Paulo (SP), at 8.30 days.
- **Longest Average Delivery Time:** Roraima (RR), at 28.98 days.

**Key Finding:** São Paulo had the highest delivered order volume and the shortest average delivery time. Rondônia recorded the highest on-time delivery rate among the states.

**Metric Definition:** On-time delivery percentage is calculated as on-time delivered orders divided by all delivered orders with a non-null estimated delivery date, multiplied by 100. Orders without an estimated delivery date are excluded from this percentage.

### 4. Seller Geolocation Coverage

- Enriched seller records with geographical coordinates using ZIP code prefixes.
- Successfully matched 3,088 out of 3,095 sellers.
- Achieved approximately 99.77% geolocation coverage.
- Retained unmatched seller records using a LEFT JOIN.

**Key Finding:** The seller geolocation analysis achieved approximately 99.77% coordinate coverage while preserving all seller records.

### 5. Seller State Revenue Analysis

Revenue was calculated using item price plus freight value and aggregated by seller state.

| Rank | Seller State | Revenue (R$) |
|---:|---|---:|
| 1 | São Paulo (SP) | 10,235,883.88 |
| 2 | Paraná (PR) | 1,458,900.73 |
| 3 | Minas Gerais (MG) | 1,224,159.80 |
| 4 | Rio de Janeiro (RJ) | 937,814.12 |
| 5 | Santa Catarina (SC) | 738,973.13 |

**Key Findings:**

- São Paulo generated the highest seller-state revenue, approximately R$10.24 million.
- Paraná ranked second with approximately R$1.46 million.
- Minas Gerais ranked third with approximately R$1.22 million.
- São Paulo accounted for approximately 64.6% of total seller-state revenue.
- The analysis covered 23 seller-state groups and 3,095 unique sellers.

**Revenue Definition:** Seller-state revenue represents the sum of item prices and freight values. It is different from monthly payment revenue, which is calculated using payment records.

## 🔐 Authentication and Configuration Notes

- Project-specific settings are maintained in the local `config.py` file.
- `config.example.py` provides an example configuration for new users.
- Google authentication is handled through the authentication flow supported by pandas-gbq.
- Google Cloud CLI with Application Default Credentials can also be used as an alternative authentication method.
- Do not commit credentials, service account keys, access tokens, or other sensitive information to GitHub.
- Ensure the Google account has the required BigQuery permissions and the BigQuery API is enabled.