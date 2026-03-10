# 📊 Marketing Performance — ETL Project

An **ETL (Extract, Transform, Load)** pipeline built with Python for cleaning and processing marketing performance data (2023–2025). The pipeline reads raw CSV data, applies data quality transformations, and exports the cleaned dataset in both **CSV** and **Parquet** formats, ready for analysis or BI tools.

---

## 🗂️ Project Structure

```
Marketing Pipeline/
├── data/
│   └── marketing_performance_2023_2025.csv   # Raw input data
├── output/
│   ├── marketing_clean.csv                   # Cleaned output (CSV)
│   └── marketing_clean.parquet               # Cleaned output (Parquet)
├── main.py                                   # ETL pipeline entry point
├── requirements.txt                          # Python dependencies
├── Dockerfile                                # Docker containerization
├── Marketing_Analysis.pdf                    # Analysis report
└── .gitignore
```

---

## ⚙️ Pipeline Overview

The pipeline follows a classic **ETL** architecture with three clearly separated stages:

### 1. 🔍 Extract
- Reads `marketing_performance_2023_2025.csv` from the `data/` directory.
- Validates file existence and non-empty content.
- Logs the number of rows loaded.

### 2. 🔧 Transform
Applies the following cleaning and transformation steps:

| Step | Description |
|------|-------------|
| **Deduplication** | Removes duplicate rows |
| **Null Handling** | Fills `Impressions` & `Clicks` with their median; fills `Conversions` & `Video_Views` with `0` |
| **Standardization** | Title-cases and strips whitespace from `Channel`, `Data_Source`, `Campaign`, `Ad_Set` |
| **Type Casting** | Enforces correct dtypes: `Date` → datetime, `Spend` → float, integer columns → int |
| **Data Validation** | Ensures `Clicks ≤ Impressions`, `Conversions ≤ Clicks`, `Spend ≥ 0` (fixes violations automatically) |
| **Metric Calculation** | Computes `CPM`, `CTR`, `CPC`, `Conversion_Rate` (then drops them — intended for BI tools) |

### 3. 💾 Load
- Exports the cleaned DataFrame to `output/marketing_clean.csv`
- Exports the cleaned DataFrame to `output/marketing_clean.parquet`
- Logs the file sizes of both outputs

---

## 🚀 Getting Started

### Prerequisites

- Python **3.12+**
- Or **Docker**

---

### ▶️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "Marketing Pipeline"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Place the raw data file** in the `data/` directory:
   ```
   data/marketing_performance_2023_2025.csv
   ```

4. **Run the pipeline:**
   ```bash
   python main.py
   ```

---

### 🐳 Run with Docker

1. **Build the Docker image:**
   ```bash
   docker build -t marketing-pipeline .
   ```

2. **Run the container** (mount local `data/` and `output/` directories):
   ```bash
   docker run --rm \
     -v "$(pwd)/data:/app/data" \
     -v "$(pwd)/output:/app/output" \
     marketing-pipeline
   ```

   > On Windows (PowerShell), replace `$(pwd)` with `${PWD}`.

---

## 📦 Dependencies

| Package | Version |
|---------|---------|
| `pandas` | 2.3.3 |
| `pyarrow` | 22.0.0 |

Install all dependencies:
```bash
pip install -r requirements.txt
```

---

## 📋 Input Data Schema

Expected columns in `marketing_performance_2023_2025.csv`:

| Column | Type | Description |
|--------|------|-------------|
| `Date` | datetime | Date of the record |
| `Channel` | string | Marketing channel (e.g., Google, Meta) |
| `Data_Source` | string | Source of the data |
| `Campaign` | string | Campaign name |
| `Ad_Set` | string | Ad set name |
| `Spend` | float | Amount spent ($) |
| `Impressions` | int | Number of impressions |
| `Clicks` | int | Number of clicks |
| `Conversions` | int | Number of conversions |
| `Video_Views` | int | Number of video views |

---

## 📤 Output

After a successful run, the `output/` directory will contain:

| File | Format | Description |
|------|--------|-------------|
| `marketing_clean.csv` | CSV | Cleaned dataset — human-readable |
| `marketing_clean.parquet` | Parquet | Cleaned dataset — optimized for analytics (~2.8x smaller than CSV) |

---

## 🪵 Logging

The pipeline uses Python's built-in `logging` module with timestamped structured logs:

```
2026-03-10 14:01:00 | INFO | ETL Process Started
2026-03-10 14:01:00 | INFO | Extract: Loading Data...
2026-03-10 14:01:01 | INFO | Dataset loaded: 5000 rows
2026-03-10 14:01:01 | INFO | Transform: Cleaning Data...
2026-03-10 14:01:01 | INFO | Dataset cleaned: 4978 rows
2026-03-10 14:01:01 | INFO | Load: Saving Data...
2026-03-10 14:01:02 | INFO | Dataset csv saved: 370.3 KB
2026-03-10 14:01:02 | INFO | Dataset parquet saved: 131.3 KB
2026-03-10 14:01:02 | INFO | ETL Process Completed
```

---

## 🏗️ Architecture

```
Raw CSV Data
     │
     ▼
┌─────────────┐
│   EXTRACT   │  
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  TRANSFORM  │ 
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    LOAD     │ 
└──────┬──────┘
       │
       ▼
   CSV + Parquet
```

---

## 🐋 Docker Details

The `Dockerfile` uses a **lightweight Python 3.12-slim** base image:

- Installs only required dependencies
- Copies the full project into `/app`
- Runs `python main.py` on container start

---

## 📊 Dashboard

The full marketing performance dashboard is available in [`Marketing_Analysis.pdf`](./Marketing_Analysis.pdf).

---

## 📄 License

This project is intended for educational and portfolio purposes.

**Built with ❤️ by Josue Armenta**

**March 10  , 2026**