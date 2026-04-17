### Hands-on Lab: Acquiring and Processing Information on the World's Largest Banks - Coursera
# 🏦 Largest Banks ETL Project

---

## 🚀 Start Here (Recommended)

For a more detailed and step-by-step implementation of this project, please refer to the Jupyter Notebook version:

👉 https://github.com/solvarhuynh/banks-etl-project

The notebook (`banks_project.ipynb`) provides:

* A clearer breakdown of each ETL stage (Extract → Transform → Load)
* Intermediate outputs for better understanding
* A more interactive and beginner-friendly workflow

This Python script version (`banks_project.py`) is optimized for automation and production-style execution, while the notebook is intended for learning and demonstration purposes.

---

## 📌 Overview

This project implements an **ETL (Extract, Transform, Load)** pipeline in Python to collect and process data about the world's largest banks by market capitalization.

### 🔍 The system automatically:

* Extracts data from Wikipedia
* Transforms currency values (USD → GBP, EUR, INR)
* Stores results in CSV and SQLite database

---

## ⚙️ Technologies Used

* Python 3
* pandas
* requests
* BeautifulSoup
* sqlite3

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/username/banks-etl-project.git
cd banks-etl-project
```

### 2. Install libraries

```bash
pip install pandas requests beautifulsoup4
```

---

## 📊 Data Sources

* Bank data:
  https://en.wikipedia.org/wiki/List_of_largest_banks

* Exchange rates CSV:
  https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMSkillsNetwork-PY0221EN-Coursera/labs/v2/exchange_rate.csv

---

## 🚀 Features

* Automated ETL pipeline
* Currency conversion
* Data storage in CSV and database
* Logging system

---

## 📂 Project Structure

```
banks-etl-project/
│── banks_project.py
│── exchange_rate.csv
│── Largest_banks_data.csv
│── Banks.db
│── code_log.txt
```

---

## ▶️ How to Run

```gitbash
py banks_project.py
```

---

## 🧠 Key Functions

* `extract()` → Scrape data from Wikipedia
* `transform()` → Convert currencies
* `load_to_csv()` → Save to CSV
* `load_to_db()` → Save to database
* `run_queries()` → Execute SQL queries
* `log_progress()` → Track execution

---

## 📌 Author

**Nghĩa Huỳnh (Solvar)**

---
