
# Databricks Streaming Pipeline (Portfolio Project)

A minimal, real-world **Databricks Structured Streaming** project you can fork to showcase your data engineering skills.  
It streams JSON events from a *landing folder* in DBFS, aggregates them with watermarking, and writes results to **Delta Lake**.

---

## ✨ What you get
- End-to-end **streaming ETL** with PySpark (read → transform → write)
- Clean, testable **transformations** in `src/transformations.py`
- **Producer** notebook to simulate real-time events
- **Delta output** with checkpoints and watermarks
- **Unit tests** with PySpark + pytest
- Optional **GitHub Actions** to run tests on every push

---

## 🧭 Architecture (Bronze → Silver)
```
[Producer: JSON files to landing] --> [Structured Streaming Read (Bronze)]
                                     --> [Transform (watermark + aggregates) (Silver)]
                                     --> [Delta tables in DBFS]
```

---

## 🛠️ Prereqs
- A Databricks workspace (any cloud), Delta-enabled runtime (e.g., 13.x+)
- A cluster (Single User or Shared, Photon optional)
- GitHub repo (or you can push this folder as-is)

> Tip: Use **DBFS paths** like `dbfs:/FileStore/streaming_demo/...` if you don't have external storage ready.

---

## 🚀 Step-by-step (hand-held)

### 1) Get the code into your GitHub
1. Download the ZIP from this ChatGPT thread and unzip it.
2. Run:
   ```bash
   cd databricks-streaming-pipeline
   git init
   git add .
   git commit -m "Initial commit: Databricks streaming demo"
   git branch -M main
   git remote add origin <YOUR_REPO_URL>
   git push -u origin main
   ```

### 2) Open it in Databricks (Repos)
- In Databricks, go to **Repos** → **Add Repo** → select your GitHub repo.
- Open the `notebooks/` folder.

### 3) Set up paths (quick config)
- Open `notebooks/00_config.py` and **Run All**.
- It creates and prints these defaults (you can change in the notebook):
  - `dbfs:/FileStore/streaming_demo/landing` (input)
  - `dbfs:/FileStore/streaming_demo/delta` (output)
  - `dbfs:/FileStore/streaming_demo/checkpoints` (checkpoint)

### 4) Generate live events
- Open `notebooks/01_producer_generate_files.py` and **Run All**.
- It will append small JSON files to your landing folder (simulates real-time traffic).
- Stop the cell when you've generated enough events (or set `TOTAL_FILES`/`EVENTS_PER_FILE`).

### 5) Run the streaming pipeline
- Open `notebooks/10_stream_read_transform_write.py` and **Run All**.
- Watch the **streaming** cell show `RUNNING`. It reads new files → transforms → writes to Delta.
- Let it run while your producer is generating files.
- Stop the stream (the cell) when you’re done.

### 6) Explore results
- Open `notebooks/20_query_results.py` and **Run All** to see:
  - Raw bronze table (optional)
  - Aggregated silver table
- Try simple SQL: `SELECT * FROM delta.'dbfs:/FileStore/streaming_demo/delta/events_agg' ORDER BY window.start DESC LIMIT 20`

### 7) Commit from Databricks
- Use **Repos** panel → **Commit & Push** back to GitHub to show your work history.

---

## 🧪 Run tests locally (optional)
```bash
# Python 3.10+ recommended
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

---

## 🧰 Extend it (good portfolio upgrades)
- Swap file source for **Autoloader** or **Kafka**
- Add **bronze/silver/gold** layering with expectations
- Register as **Unity Catalog** tables (or UC Volumes)
- Convert notebooks into a **Job** (continuous) or **Delta Live Tables**
- Add **Airflow** or **Databricks Workflows** orchestration

---

## 📁 Repo Layout
```
databricks-streaming-pipeline/
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── configs/
│   └── pipeline_config.json
├── src/
│   ├── __init__.py
│   └── transformations.py
├── notebooks/
│   ├── 00_config.py
│   ├── 01_producer_generate_files.py
│   ├── 10_stream_read_transform_write.py
│   └── 20_query_results.py
├── tests/
│   ├── conftest.py
│   └── test_transformations.py
├── tools/
│   └── sample_events.json
└── .github/workflows/
    └── tests.yml
```

---

## 📄 License
MIT — do anything, just keep the license.
