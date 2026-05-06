import pandas as pd, numpy as np

def age_band(dob, reporting_date):
    age=((pd.to_datetime(reporting_date)-pd.to_datetime(dob)).dt.days/365.25).fillna(-1)
    return pd.cut(age,[-1,25,35,45,55,200],labels=['18-25','26-35','36-45','46-55','55+'])

def income_band(monthly_income):
    return pd.cut(monthly_income,[-np.inf,4999,9999,19999,29999,49999,99999,149999,np.inf],labels=['Below 5,000','5,000-9,999','10,000-19,999','20,000-29,999','30,000-49,999','50,000-99,999','100,000-149,999','150,000+'])

def days_past_due(due_date, reporting_date, arrears):
    d=(pd.to_datetime(reporting_date)-pd.to_datetime(due_date)).dt.days
    return np.where(pd.to_numeric(arrears,errors='coerce').fillna(0)>0, np.maximum(d,0), 0)

def risk_category(days_past_due, arrears_amount):
    dpd=pd.to_numeric(days_past_due,errors='coerce').fillna(0)
    arr=pd.to_numeric(arrears_amount,errors='coerce').fillna(0)
    return np.select([(dpd==0)&(arr==0),(dpd<=30)|(arr>0),(dpd<=90),dpd>90],['Low','Medium','High','Critical'],default='Medium')
