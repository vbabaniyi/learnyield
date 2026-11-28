import sys; sys.path.insert(0,'src')
import pandas as pd, numpy as np
from learnyield.data import load_all, countries
from learnyield.external import load as wb
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv').set_index('code')
o=countries(d['oos'].dropna(subset=['oos_m','oos_f']).assign(oos=lambda x:x.oos_m+x.oos_f))
vis15=set(o[o.year>=2015].code)
u=wb('SE.PRM.UNER'); print(u.head())
u15=u[(u.year>=2015)].sort_values('year').groupby('code').tail(1).set_index('code')
miss=[c for c in meta[meta.region.notna()].index if c not in vis15]
mu=u15.reindex(miss).dropna(subset=['value'])
print('countries lacking OOS>=2015 in supplied file but with WB SE.PRM.UNER >=2015:',len(mu))
print(mu.sort_values('value',ascending=False).head(20)[['year','value']])
# school-age pop coverage
p=wb('SP.PRM.TOTL.IN').query('year==2019').set_index('code').value+wb('SP.SEC.TOTL.IN').query('year==2019').set_index('code').value
p=p[p.index.isin(meta[meta.region.notna()].index)]
for cut in (2015,2010):
    v=set(o[o.year>=cut].code); print(cut,'pop share covered',round(p[p.index.isin(v)].sum()/p.sum(),3))
print('IND,CHN,PAK,NGA pop share', (p.reindex(['IND','CHN','PAK','NGA'])/p.sum()).round(3).to_dict())
