import json,pathlib,joblib,pandas as pd
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,average_precision_score,confusion_matrix
from src.common import FEATURES,TARGET
def evaluate(model,df):
    y=df[TARGET]; p=model.predict_proba(df[FEATURES])[:,1]; pred=p>=.5
    return dict(accuracy=accuracy_score(y,pred),precision=precision_score(y,pred,zero_division=0),recall=recall_score(y,pred,zero_division=0),f1=f1_score(y,pred,zero_division=0),roc_auc=roc_auc_score(y,p),average_precision=average_precision_score(y,p),confusion_matrix=confusion_matrix(y,pred,labels=[0,1]).tolist())
if __name__=='__main__':
    result=evaluate(joblib.load('models/best.joblib'),pd.read_csv('data/test.csv')); pathlib.Path('reports/evaluation.json').write_text(json.dumps(result,indent=2)); print(result)
