import sys; sys.path.insert(0,'src')
import pandas as pd, numpy as np
from learnyield.data import load_all, countries
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv')
print(meta.columns.tolist())
o=d['oos'].dropna(subset=['oos_m','oos_f']).assign(oos=lambda x:x.oos_m+x.oos_f)
W=o[(o.code=='OWID_WRL')]
print(W[W.year>=2010][['year','oos_m','oos_f','oos']])
print(o[o.code.isna()].entity.unique())
agg=o[o.code.isna()&(o.year==2019)][['entity','oos_m','oos_f','oos']]; print(agg)
c=countries(o)
for cut in (2015,2010,2000,1900):
    lt=c[c.year>=cut].sort_values('year').groupby('code').tail(1)
    print(cut,len(lt),round(lt.oos.sum()/1e6,1),round(lt.oos.sum()/W[W.year==2019].oos.iloc[0],3))
lt=c.sort_values('year').groupby('code').tail(1).sort_values('oos',ascending=False)
print(lt.head(15)[['entity','year','oos']])
for k in ['IND','CHN','BGD','PAK','NGA','ETH','COD','IDN','USA']:
    s=c[c.code==k][['year','oos']]; print(k, s.tail(4).values.tolist())
# same-year 2019 only
y19=c[c.year==2019]; print('2019 only',len(y19),y19.oos.sum()/1e6)
# year-matched: for each year, sum of countries reporting that year / world that year
for y in range(2010,2020):
    s=c[c.year==y].oos.sum(); w=W[W.year==y].oos
    print(y,len(c[c.year==y]),round(s/1e6,1), round(s/w.iloc[0],3) if len(w) else None)
