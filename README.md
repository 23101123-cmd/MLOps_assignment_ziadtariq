# SCADA MLOps Assignment — OPC UA Demonstration Components

This repository currently contains the three SCADA/OPC UA demonstration scripts available from the project files:

- `scada/opcua_server.py` — replays rows from `data/test.csv` as OPC UA variables.
- `scada/opcua_client.py` — reads OPC UA variables and posts them to a prediction API at `http://127.0.0.1:8000/predict`.
- `scada/dashboard.py` — displays prediction scores from `reports/predictions.jsonl` in Streamlit.

## Important status

This is a **partial SCADA integration scaffold**, not the complete MLOps assignment package. The ZIP archive containing the full project could not be opened in this publishing session. Required dependencies and referenced project components (including `src/common.py`, the prediction API, and sample data) are not included here yet. Do not treat this repository as a complete or validated submission.

## Expected local layout

```
.
├── scada/
│   ├── opcua_server.py
│   ├── opcua_client.py
│   └── dashboard.py
├── data/
│   └── test.csv
├── reports/
│   └── predictions.jsonl
└── src/
    ├── common.py
    └── api.py
```

## Notes

- The OPC UA endpoint is local: `opc.tcp://127.0.0.1:4840/scada/`.
- The demo is intended for local, read-only replay; it is not connected to a live industrial control system.
- Add the remaining training, preprocessing, evaluation, API, tests, configuration, and report artifacts before submitting the complete assignment.
