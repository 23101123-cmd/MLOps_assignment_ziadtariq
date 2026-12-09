"""Independent synthetic smoke-test data; never use for submitted AI4I results."""
import numpy as np,pandas as pd
from pathlib import Path
rng=np.random.default_rng(42); n=1000
x=pd.DataFrame({'Type':rng.choice(['L','M','H'],n),'Air temperature [K]':rng.normal(300,2,n),'Process temperature [K]':rng.normal(310,2,n),'Rotational speed [rpm]':rng.normal(1500,180,n),'Torque [Nm]':rng.normal(40,12,n),'Tool wear [min]':rng.uniform(0,250,n)})
x['Machine failure']=((x['Torque [Nm]']>55)&(x['Tool wear [min]']>120)).astype(int)
Path('data').mkdir(exist_ok=True); x.to_csv('data/raw.csv',index=False)
