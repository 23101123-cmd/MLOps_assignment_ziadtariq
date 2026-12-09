import pandas as pd
FEATURES=['Type','Air temperature [K]','Process temperature [K]','Rotational speed [rpm]','Torque [Nm]','Tool wear [min]']
TARGET='Machine failure'
TAGS=dict(zip(FEATURES,['PRODUCTION_TYPE','TT_101_PV','TT_102_PV','ST_101_PV','MOTOR_101_TORQUE','TOOL_101_RUNTIME']))
def features(df):
    x=df[FEATURES].copy()
    if x.isna().any().any() or not x.Type.isin(['L','M','H']).all(): raise ValueError('Invalid telemetry')
    for c in FEATURES[1:]: x[c]=pd.to_numeric(x[c],errors='raise')
    return x
