import sys; sys.path.insert(0,'src')
import pandas as pd, numpy as np
from scipy import stats
import statsmodels.formula.api as smf
from learnyield.data import load_all, countries
from learnyield.external import load as wb
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv').set_index('code')
o=countries(d['oos'].dropna(subset=['oos_m','oos_f']).assign(oos=lambda x:x.oos_m+x.oos_f))
L=countries(d['lays']).pivot(index='code',columns='year',values='lays'); E=wb('HD.HCI.EYRS').pivot(index='code',columns='year',values='value')
x=pd.DataFrame({'lays':L[2020],'eys':E[2020]}).dropna(); x['lost']=x.eys-x.lays
x=x.join(meta[['income','region']]).join(o.groupby('code').year.max().rename('oy')); x['inv']=x.oy.isna()|(x.oy<2015)
print('lost inv vs vis',stats.ttest_ind(x[x.inv].lost,x[~x.inv].lost,equal_var=False))
m=smf.ols('lost ~ inv + C(region)',x).fit(cov_type='HC3'); print('lost inv|region',m.params['inv[T.True]'].round(2),m.pvalues['inv[T.True]'].round(3))
s=x[x.region=='Sub-Saharan Africa']; print('SSA lays inv vs vis',stats.ttest_ind(s[s.inv].lays,s[~s.inv].lays,equal_var=False))
# OOS-weighted view: where do visible OOS sit by income
oo=o[o.year>=2015].sort_values('year').groupby('code').tail(1).set_index('code').join(meta.income)
print((oo.groupby('income').oos.sum()/1e6).round(1))
# rate max
p=wb('SP.PRM.TOTL.IN').set_index(['code','year']).value+wb('SP.SEC.TOTL.IN').set_index(['code','year']).value
r=o.set_index(['code','year']).oos/p; r=r.dropna(); print('max rate',r.idxmax(),r.max().round(3))
print('income labels file is current classification; sample', meta.loc[['IND','NGA','IDN','DZA']].income.to_dict())
