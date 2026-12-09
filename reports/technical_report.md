# SCADA-based Machine Fault Classification — MLOps Assignment 02
SZABIST Islamabad | MS DS&CS | Submitted to Dr. Asif Mehmood
Student name: __________ | Registration number: __________

## 4.1 Introduction
Industrial machines are monitored by SCADA through process tags such as speed, torque and temperature. Fixed alarm thresholds cannot always capture interactions among signals. This project implements an advisory classification pipeline alongside SCADA. The objective is reproducible data processing, experiment comparison, deployment and monitoring, not autonomous control.

## 4.2 Methodology
AI4I 2020 is a public synthetic industrial benchmark with 10,000 observations. The acquisition script downloads the UCI archive. Six inputs are selected: product type, air and process temperatures (K), rotational speed (rpm), torque (Nm) and tool wear (min). The target is Machine failure. IDs and the five failure flags are excluded to avoid leakage. The split is stratified 80/20 with seed 42; scaling and one-hot encoding are fitted within each training fold. Logistic regression and random forest use balanced class weights. Five-fold stratified CV compares average precision, ROC-AUC, F1, precision and recall. The winner is chosen by average precision, appropriate for a rare failure class; the test split is evaluated only after selection. The threshold is 0.5 and is not optimized for plant costs.

Git tracks code and configuration; DVC tracks the raw dataset and stage outputs. A local remote preserves data versions; the CI workflow reconstructs data from the public source. DVC stages preprocess, train, evaluate and monitor. MLflow logs parameters, cross-validation metrics and joblib artifacts for both runs to a SQLite backend. Docker packages the selected model and FastAPI dependencies. OPC UA replays held-out rows as read-only tags, with a client sending them to FastAPI; prediction scores and timestamps are recorded for the Streamlit dashboard. GitHub Actions retrains, tests, builds and smoke-tests a container. See architecture.mmd for its editable source.

## 4.3 Implementation details
`src/acquire.py` retrieves data; `src/preprocess.py` validates and splits it; `src/train.py` trains both pipelines; `src/evaluate.py` generates test metrics; `src/api.py` validates SCADA tags and logs predictions; `src/monitor.py` checks drift; `scada/` contains OPC UA server, client and dashboard. `params.yaml` sets forest trees/depth; `dvc.yaml` defines dependencies and outputs; `.dvc/config` declares local storage; `.github/workflows/ci-cd.yml` implements CI; Dockerfile defines the runtime. See README for commands and screenshots required.

## 4.4 Results and evaluation
Actual AI4I execution is pending. Fill this section with measured results from reports/experiments.json, reports/evaluation.json and reports/monitor_shifted.json after running DVC. Record both model runs' CV average precision, ROC-AUC, F1, recall, precision; selected model; test confusion matrix and metrics. Attach MLflow, DVC, Docker, Swagger, OPC UA and Actions screenshots. The supplied smoke-test log documents an independent artificial fixture, not AI4I performance. Do not report its metrics as benchmark results.

## 4.5 Discussion
Monitoring applies two-sample Kolmogorov–Smirnov tests to numeric inputs (KS > 0.15 and p < 0.01), total variation > 0.15 for product type, alert-rate changes > 0.10 and recall reduction > 0.10 when labels exist. These are heuristic review triggers, not safety limits. The simulated stress test adds 15 Nm torque and subtracts 200 rpm. Incoming unlabeled records cannot establish model accuracy. Confirmed maintenance labels, sufficient sample size and operator review are required before retraining. Dataset rows are synthetic and replay timing is artificial; no validated forecast horizon or real SCADA connection exists. Real deployments need authenticated read-only gateways, network segmentation, quality flags, timestamp alignment, model approval and rollback. CI smoke-tests deployment but does not release to a permanent host.

## 4.6 Conclusion
The implementation provides a reproducible educational SCADA fault advisory workflow with source and data versioning, tracking, automation, containerization and monitoring. Its industrial usefulness remains to be validated using real timestamped data and maintenance outcomes. Complete execution evidence must be collected before submission.

## 4.7 References
- AI4I 2020 Predictive Maintenance Dataset (2020), UCI Machine Learning Repository, https://doi.org/10.24432/C5HS5C (CC BY 4.0).
- DVC documentation: https://dvc.org/doc
- MLflow documentation: https://mlflow.org/docs/latest/
- Scikit-learn: https://scikit-learn.org/stable/
- FastAPI: https://fastapi.tiangolo.com/
- Docker: https://docs.docker.com/
- GitHub Actions: https://docs.github.com/actions
- asyncua: https://github.com/FreeOpcUa/opcua-asyncio
