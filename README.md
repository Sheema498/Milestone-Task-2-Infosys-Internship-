# 📊 Log Processing Pipeline (Milestone Task 2 - Infosys Internship)

## 📌 Project Overview

This project simulates a **log processing pipeline** that generates, ingests, processes, and analyzes logs from multiple services.

It mimics a real-world system where logs are continuously generated and processed efficiently using parallel and distributed computing tools.

## 🚀 Features

* ✅ Log generation (synthetic data)
* ✅ Data ingestion pipeline
* ✅ Log parsing and transformation
* ✅ Parallel processing using Dask
* ✅ Distributed processing using Ray
* ✅ Throughput calculation
* ✅ CSV-based storage system

## 🛠️ Tech Stack

* Python
* Dask
* Ray
* CSV (for storage)
* 
## 📂 Project Structure

```
Milestone Task-2/
│
├── config.py
├── ingestion.py
├── parser.py
├── log_generator.py
├── dask_pipeline.py
├── ray_pipeline.py
├── throughput.py
├── main.py
│
├── sample_logs/
│   └── logs.csv
│
├── Diagrams/
│   └── Log Processing Workflow.png
│
└── __pycache__/
```

---

## ⚙️ Workflow

1. Generate logs using `log_generator.py`
2. Store logs in CSV format
3. Ingest logs using `ingestion.py`
4. Parse logs using `parser.py`
5. Process logs using:

   * Dask pipeline
   * Ray pipeline
6. Calculate performance using `throughput.py`

---

## 🔄 System Architecture Diagram

![System Architecture](screenshots/architecture.png)

---

## 📸 Screenshots

### 🔹 Log Generation Output

![Log Output](screenshots/log_output.png)

### 🔹 Pipeline Execution

![Pipeline](screenshots/pipeline.png)

### 🔹 GitHub Upload

![GitHub](screenshots/github.png)

---

## ▶️ How to Run

```bash
python log_generator.py
python main.py
```

---

## 📈 Output

* Logs stored in CSV format
* Processed logs
* Throughput metrics (performance analysis)
