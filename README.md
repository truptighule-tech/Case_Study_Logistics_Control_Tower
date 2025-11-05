# Logistics Control Tower — Starter Project (Synthetic Data & Pipeline Skeleton)

This is a starter skeleton for a Logistics Control Tower (LCT) data engineering project.
It contains synthetic data generator scripts, simple ingestion & streaming skeletons,
a batch ETL Airflow DAG skeleton, a tiny model training/example, a minimal FastAPI model server,
and a Dash dashboard skeleton.

## Structure
- `data/generate_logistics_datasets.py` — Generate synthetic CSVs into `data_outputs/`.
- `data_outputs/` — Output folder for generated CSVs (created when generator runs).
- `producers/kafka_producer.py` — Optional: replay CSVs into Kafka topics `shipments` and `gps`.
- `ingestion/spark_streaming.py` — Spark Structured Streaming local-friendly skeleton.
- `etl/airflow_dags/lct_etl_dag.py` — Airflow DAG skeleton for batch ETL tasks.
- `models/train_eta.py` — Demo model training script; produces a dummy RandomForest model.
- `models/serve_model.py` — FastAPI model server that serves the trained demo model.
- `dashboard/dash_app.py` — Minimal Dash app to visualize sample shipments data.
- `docker/docker-compose.yml` — Compose file with Kafka, Zookeeper, Postgres, MinIO for dev.
- `requirements.txt` — Python dependencies for development.

## Quickstart (local)
1. Create a Python environment and install packages:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Generate synthetic datasets:
   ```bash
   python data/generate_logistics_datasets.py
   ```
   This will create `data_outputs/` with several CSVs (suppliers.csv, shipments.csv, gps_events.csv, ...)

3. (Optional) Start dev infra (Docker Compose):
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```
   This will run Kafka, Zookeeper, Postgres and MinIO (local dev).

4. (Optional) Replay CSVs into Kafka:
   ```bash
   python producers/kafka_producer.py
   ```

5. Run the Spark streaming example (requires spark setup):
   ```bash
   # ensure pyspark is available; then:
   python ingestion/spark_streaming.py
   ```

6. Train demo model:
   ```bash
   python models/train_eta.py
   ```

7. Run the FastAPI model server:
   ```bash
   python models/serve_model.py
   ```

8. Run Dash dashboard:
   ```bash
   python dashboard/dash_app.py
   ```

## Next steps
- Hook Spark to Kafka for true streaming ingestion.
- Harden Airflow DAGs and add data quality checks (Great Expectations).
- Add model retraining schedule and a feature store.
- Extend dashboard with maps, KPIs, and alerts integration.
