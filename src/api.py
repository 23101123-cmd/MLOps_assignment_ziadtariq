import os,json,joblib,pandas as pd
from datetime import datetime,timezone
from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Literal
from pathlib import Path
from src.common import TAGS,FEATURES
app=FastAPI(title='SCADA fault advisory')
class Telemetry(BaseModel):
    PRODUCTION_TYPE:Literal['L','M','H']
    TT_101_PV:float=Field(gt=0,allow_inf_nan=False)
    TT_102_PV:float=Field(gt=0,allow_inf_nan=False)
    ST_101_PV:float=Field(gt=0,allow_inf_nan=False)
    MOTOR_101_TORQUE:float=Field(ge=0,allow_inf_nan=False)
    TOOL_101_RUNTIME:float=Field(ge=0,allow_inf_nan=False)
@app.get('/health')
def health(): return {'model_ready':Path('models/best.joblib').exists()}
@app.post('/predict')
def predict(payload:Telemetry):
    model=joblib.load('models/best.joblib'); raw=payload.model_dump(); row={c:raw[t] for c,t in TAGS.items()}
    p=float(model.predict_proba(pd.DataFrame([row],columns=FEATURES))[0,1]); result={'fault_score':p,'advisory':p>=.5,'action':'Inspect equipment' if p>=.5 else 'Continue observation'}
    log=Path(os.getenv('PREDICTION_LOG','reports/predictions.jsonl')); log.parent.mkdir(exist_ok=True)
    with log.open('a') as f: f.write(json.dumps({'timestamp':datetime.now(timezone.utc).isoformat(),**row,**result})+'\n')
    return result
