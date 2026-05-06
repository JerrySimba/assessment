import pandas as pd, re

def clean_columns(df):
    df=df.copy(); df.columns=[re.sub(r'[^0-9a-zA-Z]+','_',str(c).strip().lower()).strip('_') for c in df.columns]; return df

def parse_money(s):
    return pd.to_numeric(pd.Series(s).astype(str).str.replace(r'[^0-9.-]','',regex=True),errors='coerce')

def parse_dates(s):
    return pd.to_datetime(s,errors='coerce',dayfirst=False)
