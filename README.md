# SCADA MLOps — Industrial Predictive Maintenance
Educational SCADA advisory pipeline using UCI AI4I 2020 synthetic industrial data. This project classifies current machine-failure status; it does not forecast remaining useful life and does not connect to or control a live plant.

## Quick start (Python 3.11)
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.acquire
dvc add data/raw.csv
git add .
git commit -m "Add AI4I dataset pointer"
dvc repro
pytest -q
```
If download fails, download the CSV from https://archive.ics.uci.edu/dataset/601/ai4i and save it as data/raw.csv.

## MLflow
```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db --port 5000
```
Open http://localhost:5000 to compare logistic regression and random forest runs.

## Docker API
After training:
```bash
docker build -t scada-mlops .
docker run --rm -p 8000:8000 -v "$(pwd)/reports:/app/reports" scada-mlops
```
Open http://localhost:8000/docs. POST /predict example:
```json
{"PRODUCTION_TYPE":"L","TT_101_PV":300,"TT_102_PV":310,"ST_101_PV":1500,"MOTOR_101_TORQUE":40,"TOOL_101_RUNTIME":100}
```

## SCADA demonstration
Run API in one terminal, then in three terminals:
```bash
python -m scada.opcua_server
python -m scada.opcua_client
streamlit run scada/dashboard.py
```
The OPC UA server replays held-out benchmark rows as local tags. The client reads tags and posts them to FastAPI. No PLC writes are made.

## Monitoring
```bash
python -m src.monitor
python -m src.monitor --simulate
python -m src.monitor --live
```
Live mode requires logged predictions. Performance metrics require ground-truth labels.

## GitHub Actions
The workflow in .github/workflows/ci-cd.yml downloads AI4I, runs DVC, tests, builds Docker and smoke-tests the API. It is CI verification, not deployment to a permanent host.

## DVC note
.dvc/config uses a local remote path for demonstration. Configure a shared cloud remote for collaboration; local cache is not uploaded to GitHub. The dataset itself is acquired from UCI by CI.

## Submission evidence
Capture DVC pipeline and hashes, MLflow runs, Docker/Swagger prediction, OPC UA client and dashboard, monitoring output and GitHub Actions run. Replace the placeholders in reports/technical_report.md with your own measured results and screenshots. Do not claim the simulated data or stress test is real plant evidence.

## Dataset
UCI AI4I 2020 Predictive Maintenance Dataset, DOI https://doi.org/10.24432/C5HS5C, CC BY 4.0.
