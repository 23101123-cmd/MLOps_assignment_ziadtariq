import streamlit as st,pandas as pd
from pathlib import Path
st.title('SCADA | Machine 101 maintenance advisory')
p=Path('reports/predictions.jsonl')
if p.exists() and p.stat().st_size:
    df=pd.read_json(p,lines=True); latest=df.iloc[-1]; st.metric('Fault score',f'{latest.fault_score:.1%}'); st.write(latest.action); st.line_chart(df.set_index('timestamp').fault_score); st.dataframe(df.tail(20))
else: st.info('Run the API and OPC UA replay client first.')
if st.button('Refresh'): st.rerun()