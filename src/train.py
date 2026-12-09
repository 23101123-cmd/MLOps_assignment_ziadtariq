import json,pathlib,os,contextlib
import pandas as pd,joblib,yaml
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold,cross_validate
from src.common import FEATURES,TARGET
def train(track=True):
    if track:
        import mlflow
        mlflow.set_tracking_uri(os.getenv('MLFLOW_TRACKING_URI','sqlite:///mlflow.db')); mlflow.set_experiment('scada-machine-faults')
    cfg=yaml.safe_load(open('params.yaml')); df=pd.read_csv('data/train.csv'); X=df[FEATURES]; y=df[TARGET]
    candidates={'logistic':LogisticRegression(class_weight='balanced',max_iter=1000,random_state=42),'random_forest':RandomForestClassifier(n_estimators=cfg['forest']['trees'],max_depth=cfg['forest']['depth'],class_weight='balanced',random_state=42,n_jobs=2)}
    results={}; models={}; pathlib.Path('models').mkdir(exist_ok=True); pathlib.Path('reports').mkdir(exist_ok=True)
    for name,est in candidates.items():
        pipe=Pipeline([('prep',ColumnTransformer([('type',OneHotEncoder(handle_unknown='ignore'),['Type']),('numeric',StandardScaler(),FEATURES[1:])])),('model',est)])
        with (mlflow.start_run(run_name=name) if track else contextlib.nullcontext()):
            scores=cross_validate(pipe,X,y,cv=StratifiedKFold(5,shuffle=True,random_state=42),scoring=['average_precision','roc_auc','f1','recall','precision'],n_jobs=1)
            metrics={k[5:]:float(v.mean()) for k,v in scores.items() if k.startswith('test_')}; results[name]=metrics
            pipe.fit(X,y); models[name]=pipe; path=f'models/{name}.joblib'; joblib.dump(pipe,path)
            if track: mlflow.log_params({'model':name,'seed':42,**est.get_params()}); mlflow.log_metrics(metrics); mlflow.log_artifact(path)
    winner=max(results,key=lambda n:results[n]['average_precision']); joblib.dump(models[winner],'models/best.joblib'); results['selected']=winner
    pathlib.Path('reports/experiments.json').write_text(json.dumps(results,indent=2)); print(json.dumps(results,indent=2))
if __name__=='__main__':
    import sys
    train('--no-mlflow' not in sys.argv)
