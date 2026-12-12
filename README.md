<div align="center">

# 🛒 Olist E-Commerce Data Warehouse & Analytics Platform

**An end-to-end cloud data engineering pipeline on Azure — Medallion architecture, Delta Lake and a governed Gold star schema.**

![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-00ADD4?style=for-the-badge&logo=delta&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

*DEPI Graduation Project*

</div>

---

## 📌 Overview

This project builds a cloud-based data engineering pipeline around the **Brazilian Olist e-commerce dataset**. It integrates order, customer, product, seller, payment and delivery information, applies data-quality transformations, and prepares curated dimensional tables for analytics.

Dataset: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle).

## 🏗️ Architecture

```mermaid
flowchart LR
    A[(Source CSV files)] --> B[Azure Data Factory]
    B --> C[(ADLS Gen2)]
    M[(MongoDB<br/>product_categories)] --> S
    C --> BR[🟤 Bronze<br/>raw data]
    BR --> S[⚪ Silver<br/>cleaned & joined]
    S --> G[🟡 Gold<br/>star schema]
    G --> Q[Databricks SQL<br/>dashboard]
    G -.planned.-> P[Power BI]
    UC{{Unity Catalog<br/>governance}} -.- C
```

## 🥉🥈🥇 Medallion Layers

| Layer | What happens |
|---|---|
| 🟤 **Bronze** | Raw source data preserved exactly as received. |
| ⚪ **Silver** | Trimming, deduplication, null-row handling, type conversion, referential-integrity checks, derived delivery metrics, and joins across orders, customers, payments, items, products and sellers. MongoDB `product_categories` (71 rows) adds category-name enrichment. A `dq_report` Delta table logs every data-quality rule and the rows it affected. |
| 🟡 **Gold** | Curated fact and dimension tables, registered in Unity Catalog for SQL and BI consumption. |

## ⭐ Dimensional Model

| Table | Type | Grain | Rows |
|---|---|---|---:|
| `fact_sales` | Fact | One row per order item | 112,650 |
| `fact_orders` | Fact | One row per order | 99,441 |
| `dim_customers` | Dimension | Customer | 99,441 |
| `dim_products` | Dimension | Product | 32,951 |
| `dim_sellers` | Dimension | Seller | 3,095 |
| `dim_date` | Dimension | Calendar date | 800 |

Silver `final_orders`: **118,434 rows × 41 columns** (recorded result).

> ⚠️ **Respect the grain.** Sales are calculated from item-level `price` in `fact_sales`. Payment values can repeat after one-to-many joins and must not be blindly summed.

## 📊 Recorded Business Metrics

| Metric | Value |
|---|---:|
| 💰 Sales (price) | 13,591,643.70 |
| 🚚 Freight value | 2,251,909.54 |
| 🧾 Orders with items | 98,666 |
| ✅ Delivered orders | 96,478 |
| ⏱️ Average delivery time | 12.5 days |
| ⏳ Delay rate | 6.8% |

## 📁 Repository Structure

```text
E-Commerce-Sales-Data-Warehouse-Analytics-Platform-Data/
├── data/                           # Olist CSVs + forEachinput.json
├── notebooks/
│   └── Olist_Pipeline.ipynb        # Full Databricks notebook
├── src/pyspark/                    # Notebook cells exported in original order
│   ├── 01_ingestion/               # Reading raw CSVs from Bronze
│   ├── 02_mongodb_enrichment/      # MongoDB category enrichment
│   ├── 03_silver/                  # Cleaning, DQ rules, integrity, metrics
│   └── 04_gold/                    # Dimensions, facts, validation
├── sql/dashboard/                  # Databricks SQL dashboard queries
└── docs/
    └── Olist_Project_Documentation.docx
```

Each exported file keeps its original notebook cell number (`cell_11_clean_orders.py` = cell 11), so it is easy to trace back to the notebook.

## 🔐 Security & Governance

- Databricks Serverless accesses ADLS Gen2 through **Unity Catalog** objects: a **Storage Credential** and **External Location** backed by an **Azure Access Connector** managed identity.
- No storage keys or `spark.conf` secrets in the notebooks.
- The MongoDB password is read from a **Databricks secret scope** (`dbutils.secrets.get("olist", "mongo_password")`) — never hard-coded.

## ▶️ How to Run

1. Run the Azure Data Factory pipeline (driven by `data/forEachinput.json`) to copy the CSV files into `Bronze/`.
2. Configure a Unity Catalog Storage Credential and External Location for that container.
3. Create a Databricks secret scope named `olist` with a `mongo_password` key.
4. Import `notebooks/Olist_Pipeline.ipynb` into Databricks and run the cells top to bottom.
5. Update the storage account / container names and the catalog name to match your environment.
6. Optionally schedule it as a Databricks Job (`olist_pipeline`).

## 🧭 Status & Limitations

- ✅ Bronze → Silver → Gold pipeline, Gold star schema and Databricks SQL dashboard queries.
- 🕒 **Power BI** is a planned reporting layer and is not claimed as completed.
- ℹ️ Auto Loader can be shown as an incremental-ingestion extension, but this repository does not present it as production real-time streaming.
- ℹ️ Cells 8 and 10 contain the same data-quality helper functions (kept as in the original notebook).

## 🚀 Future Improvements

- [ ] Incremental Gold loads
- [ ] Automated data-quality assertions
- [ ] Monitoring and alerting
- [ ] Delta optimization
- [ ] Completed Power BI reporting layer

---

<div align="center">Built with ☁️ Azure · ⚡ Databricks · 🐍 PySpark</div>
