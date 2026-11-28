import sys; sys.path.insert(0,'src')
import pandas as pd, numpy as np
from scipy import stats
import statsmodels.formula.api as smf
from learnyield.data import load_all, countries
from learnyield.external import load as wb
rng=np.random.default_rng(0)
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv').set_index('code')
u=wb('SE.PRM.UNER'); print('UNER IND/CHN', u[u.code.isin(['IND','CHN'])].dropna(subset=['value']).sort_values('year').groupby('code').tail(2)[['code','year','value']].values.tolist())
o=countries(d['oos'].dropna(subset=['oos_m','oos_f']).assign(oos=lambda x:x.oos_m+x.oos_f))
L=countries(d['lays']).pivot(index='code',columns='year',values='lays')
lr=L[2018].combine_first(L[2017])
olat=o.groupby('code').year.max()
x=pd.DataFrame({'lays':lr}).join(olat.rename('oy')).join(meta[['region','income']])
x=x.dropna(subset=['lays'])
g_none=x[x.oy.isna()]; g_stale=x[x.oy<2015]; g_cur=x[x.oy>=2015]
print('no OOS n',len(g_none),g_none.lays.mean().round(2),'stale n',len(g_stale),g_stale.lays.mean().round(2),'cur n',len(g_cur),g_cur.lays.mean().round(2))
print(g_none.region.value_counts().to_dict()); print(g_none.index.tolist())
inv=x[(x.oy.isna())|(x.oy<2015)]; vis=x[x.oy>=2015]
print('invisible(no or <2015) n',len(inv),inv.lays.mean().round(2),'visible',len(vis),vis.lays.mean().round(2), stats.ttest_ind(inv.lays,vis.lays,equal_var=False))
# within region
x['inv']=(x.oy.isna())|(x.oy<2015)
print(x.groupby(['region','inv']).lays.agg(['size','mean']).round(2))
m=smf.ols('lays ~ inv + C(region)',x).fit(cov_type='HC3'); print('inv|region',m.params['inv[T.True]'].round(2),m.bse['inv[T.True]'].round(2),m.pvalues['inv[T.True]'].round(3))
m=smf.ols('lays ~ inv + C(income)',x).fit(cov_type='HC3'); print('inv|income',m.params['inv[T.True]'].round(2),m.bse['inv[T.True]'].round(2),m.pvalues['inv[T.True]'].round(3))
# --- income U
E=wb('HD.HCI.EYRS').pivot(index='code',columns='year',values='value')
z=pd.DataFrame({'lays':L[2020],'eys':E[2020]}).dropna(); z['lost']=z.eys-z.lays; z['hlo_ratio']=z.lays/z.eys
z=z.join(meta[['income','region']])
print(z.groupby('income').agg(n=('lost','size'),med=('lost','median'),mean=('lost','mean'),sd=('lost','std')).round(2))
def bci(v): 
    b=[np.median(rng.choice(v,len(v))) for _ in range(4000)]; return np.percentile(b,[2.5,97.5]).round(2)
for k,gp in z.groupby('income'): print(k,bci(gp.lost.values))
lm=z[z.income=='Lower middle income'].lost; um=z[z.income=='Upper middle income'].lost
print('LMI vs UMI MW',stats.mannwhitneyu(lm,um))
print('lost vs eys corr',z[['lost','eys']].corr().iloc[0,1].round(3),' ratio LAYS/EYS range',z.hlo_ratio.min().round(3),z.hlo_ratio.max().round(3))
# implied HLO = 625*LAYS/EYS ; lost = EYS*(1-HLO/625)
z['hlo']=625*z.lays/z.eys; print('implied HLO range',z.hlo.min().round(0),z.hlo.max().round(0))
# quadratic in log GDP
g=wb('NY.GDP.PCAP.CD').query('year==2018').set_index('code').value
z=z.join(np.log(g).rename('lg')).dropna(subset=['lg'])
q=smf.ols('lost ~ lg + I(lg**2)',z).fit(cov_type='HC3'); print('quad',q.params.round(3).to_dict(),q.pvalues.round(4).to_dict(),'peak gdp', round(np.exp(-q.params['lg']/(2*q.params['I(lg ** 2)'])),0),'n',len(z))
# Lost years at 1/0 HLO ceiling: Singapore
print(z.loc[['SGP','FIN','USA','NGA','NER','TCD']][['eys','lays','lost','hlo']].round(2))
# income x carried forward
cf=set(['ARE','ARG','AUS'])
