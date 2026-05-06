import pandas as pd

def check_no_duplicate_key(df, keys):
    n=df.duplicated(keys).sum()
    return {'check':'uniqueness','status':'PASS' if n==0 else 'FAIL','failed_rows':int(n)}

def check_null_threshold(df, column, threshold_pct):
    pct=df[column].isna().mean()*100
    return {'check':f'null_threshold_{column}','status':'PASS' if pct<=threshold_pct else 'FAIL','value':round(pct,2),'threshold':threshold_pct}

def check_range(df, column, low, high):
    s=pd.to_numeric(df[column],errors='coerce')
    n=((s<low)|(s>high)).sum()
    return {'check':f'range_{column}','status':'PASS' if n==0 else 'FAIL','failed_rows':int(n),'range':f'{low}-{high}'}

def check_referential_integrity(child, parent, child_key, parent_key):
    missing=~child[child_key].isin(parent[parent_key])
    return {'check':'referential_integrity','status':'PASS' if missing.sum()==0 else 'FAIL','failed_rows':int(missing.sum())}
