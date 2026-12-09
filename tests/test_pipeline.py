import pandas as pd, pytest
from src.common import features,FEATURES,TAGS
from fastapi.testclient import TestClient
from src.api import app
from pathlib import Path

def test_feature_selection():
    row=dict(zip(FEATURES,['L',300,310,1500,40,100])); row['TWF']=1; assert list(features(pd.DataFrame([row])).columns)==FEATURES

def test_validation():
    assert TestClient(app).post('/predict',json={}).status_code==422

def test_prediction(tmp_path,monkeypatch):
    if not Path('models/best.joblib').exists(): pytest.skip('Train first')
    monkeypatch.setenv('PREDICTION_LOG',str(tmp_path/'pred.jsonl')); row=dict(zip(TAGS.values(),['L',300,310,1500,40,100])); response=TestClient(app).post('/predict',json=row); assert response.status_code==200; assert 0<=response.json()['fault_score']<=1; assert (tmp_path/'pred.jsonl').exists()
