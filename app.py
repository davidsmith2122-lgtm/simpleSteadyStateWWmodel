import streamlit as st
from model import calculate, DEFAULTS, LABELS, INPUT_ROWS
st.set_page_config(page_title='MLE Wastewater Model',layout='wide',page_icon='💧')
st.title('💧 MLE Wastewater Modelling Tool')
st.caption('Steady-state process calculations translated from the Excel MLE Model worksheet. Units and calculation assumptions retained.')
units={7:'ML/day',8:'°C',11:'mg/L',16:'mg COD/L',17:'mg COD/L',19:'mg COD/L',20:'mg COD/L',22:'mg/L',25:'mg N/L',27:'mg N/L',29:'mg N/L',30:'mg N/L',36:'L/day',61:'days',74:'mg/L',76:'m',81:'m³',82:'m',142:'fraction'}
groups={'Design & operating conditions':[7,8,9,10,11], 'Influent COD and solids':[16,17,19,20,22], 'Influent nitrogen':[25,27,28,29,30], 'Carbon dosing':[34,36], 'Biomass kinetics':[40,41,43,44], 'Sludge age':[57,58,61], 'Reactor sizing':[74,76,81,82,87], 'Sludge handling':[124,142]}
with st.sidebar:
 st.header('Model inputs')
 if st.button('Reset to defaults'):
  for key in list(st.session_state):
   if key.startswith('input_'): del st.session_state[key]
  st.rerun()
 overrides={}
 for group,rows in groups.items():
  with st.expander(group,expanded=group=='Design & operating conditions'):
   for r in rows:
    original=DEFAULTS.get(r)
    if original is None: continue
    label=f'{LABELS.get(r,"Parameter")} (C{r})' + (f' [{units[r]}]' if r in units else '')
    if r==34: overrides[r]=st.selectbox(label,['Methanol','Liquid Sucrose'],index=0,key=f'input_{r}')
    elif r==87: overrides[r]=st.selectbox(label,['MLSS','Volume'],index=['MLSS','Volume'].index(original),key=f'input_{r}')
    elif r==124: overrides[r]=st.selectbox(label,['RAS','ML'],index=['RAS','ML'].index(original),key=f'input_{r}')
    else: overrides[r]=st.number_input(label,value=float(original),format='%.5f',key=f'input_{r}')
try:
 c=calculate(overrides)
except ValueError as e:
 st.error(str(e));st.stop()
def fmt(r):
 x=c[r];return f'{x:,.3f}' if isinstance(x,(int,float)) else str(x)
st.subheader('Key results')
metrics=[(111,'Effluent TN','mg/L'),(118,'Oxygen requirement','kg/day'),(88,'Selected reactor volume','m³'),(89,'Selected MLSS','mg/L'),(122,'Sludge production','kg/day'),(143,'Thickened sludge','m³/day')]
for start in (0,3):
 cols=st.columns(3)
 for col,(r,name,unit) in zip(cols,metrics[start:start+3]):col.metric(name,fmt(r)+' '+unit)
st.divider()
outputs={'SRT and biomass':[59,60,64,65,66,67,68,69,70], 'Reactor sizing':[75,77,78,83,84,85,88,89], 'Nitrification and denitrification':[92,93,94,95,96,97,100,101,102,105,106,107,108,109,110,111], 'Oxygen demand':[114,115,116,117,118], 'Sludge handling':[121,122,123,127,128,129,132,133,134,137,138,139,143]}
for title,rows in outputs.items():
 with st.expander(title,expanded=title=='Nitrification and denitrification'):
  st.dataframe([{'Cell':f'C{r}','Parameter':LABELS.get(r,''),'Value':fmt(r)} for r in rows],hide_index=True,use_container_width=True)
import csv,io
buf=io.StringIO();writer=csv.writer(buf);writer.writerow(['Cell','Parameter','Value']);writer.writerows((f'C{r}',LABELS.get(r,''),value) for r,value in sorted(c.items()))
st.download_button('Download results (CSV)',buf.getvalue(),'mle_results.csv','text/csv')
st.info('Engineering check: This is a direct translation of the spreadsheet calculation logic, not an independently calibrated or verified process model. Check input validity, mass balances and model applicability before design use.')
