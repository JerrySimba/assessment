import os, glob, pandas as pd
BASE=os.path.dirname(os.path.dirname(__file__))
RAW=os.path.join(BASE,'data','raw')
OUT=os.path.join(BASE,'outputs')
os.makedirs(OUT,exist_ok=True)

def profile(df,name):
    return pd.DataFrame({'dataset':name,'column':df.columns,'dtype':[str(df[c].dtype) for c in df.columns],'null_pct':[round(df[c].isna().mean()*100,2) for c in df.columns],'unique_count':[df[c].nunique(dropna=True) for c in df.columns]})
rows=[]
for f in glob.glob(os.path.join(RAW,'Credit Data (1)','Credit Data','*.csv')):
    df=pd.read_csv(f,low_memory=False)
    rows.append(profile(df,os.path.basename(f)))
for f in glob.glob(os.path.join(RAW,'Sales and Customer Data (1)','*.xlsx'))+[os.path.join(RAW,'NPS Data (1).xlsx')]:
    xl=pd.ExcelFile(f)
    for s in xl.sheet_names:
        df=pd.read_excel(f,sheet_name=s)
        rows.append(profile(df,os.path.basename(f)+'::'+s))
pd.concat(rows,ignore_index=True).to_csv(os.path.join(OUT,'profiling_summary.csv'),index=False)
print('wrote outputs/profiling_summary.csv')
