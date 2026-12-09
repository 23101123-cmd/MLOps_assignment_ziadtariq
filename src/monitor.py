import argparse,json,pathlib,pandas as pd,joblib
from scipy.stats import ks_2samp
from src.common import FEATURES,TARGET
from src.evaluate import evaluate
def monitor(ref,current,model):
    drift={c:{'ks':float(ks_2samp(ref[c],current[c]).statistic),'p':float(ks_2samp(ref[c],current[c]).pvalue)} for c in FEATURES[1:]}
    freq=ref.Type.value_counts(normalize=True); curr=current.Type.value_counts(normalize=True)
    tv=float((freq.reindex(['L','M','H'],fill_value=0)-curr.reindex(['L','M','H'],fill_value=0)).abs().sum()/2)
    scores=model.predict_proba(current[FEATURES])[:,1]; base=model.predict_proba(ref[FEATURES])[:,1]
    baseline=evaluate(model,ref) if TARGET in ref else None
    performance=evaluate(model,current) if TARGET in current and current[TARGET].nunique()==2 else None
    alert=any(v['ks']>.15 and v['p']<.01 for v in drift.values()) or tv>.15 or abs(float((scores>=.5).mean()-(base>=.5).mean()))>.1 or bool(performance and baseline and baseline['recall']-performance['recall']>.1)
    return {'numeric_drift':drift,'type_total_variation':tv,'baseline_alert_rate':float((base>=.5).mean()),'current_alert_rate':float((scores>=.5).mean()),'baseline_performance':baseline,'current_performance':performance,'review_required':alert}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--simulate',action='store_true'); p.add_argument('--live',action='store_true'); a=p.parse_args()
    ref=pd.read_csv('data/test.csv'); current=pd.read_json('reports/predictions.jsonl',lines=True) if a.live else ref.copy()
    if a.simulate: current['Torque [Nm]']+=15; current['Rotational speed [rpm]']-=200
    name='live' if a.live else 'shifted' if a.simulate else 'baseline'
    result=monitor(ref,current,joblib.load('models/best.joblib')); pathlib.Path(f'reports/monitor_{name}.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
