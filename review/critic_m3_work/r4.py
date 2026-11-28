import sys; sys.path.insert(0,'src')
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
from sklearn.model_selection import KFold, cross_val_score
from sklearn.linear_model import LinearRegression
from learnyield.data import load_all, countries
from learnyield.external import load as wb
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv').set_index('code')
o=countries(d['oos'].dropna(subset=['oos_m','oos_f']).assign(oos=lambda x:x.oos_m+x.oos_f))
L=countries(d['lays']).pivot(index='code',columns='year',values='lays')
E=wb('HD.HCI.EYRS').pivot(index='code',columns='year',values='value')
x=pd.DataFrame({'lays':L[2020],'eys':E[2020]}).dropna(); x['lost']=x.eys-x.lays; x['waste']=x.lost/x.eys
x=x.join(meta[['income','region']]); oy=o.groupby('code').year.max(); x=x.join(oy.rename('oy'))
x['inv']=x.oy.isna()|(x.oy<2015)
print(x.groupby('inv')[['lost','waste','lays','eys']].agg(['size','mean']).round(2))
# spending
sp=wb('SE.XPD.PRIM.PC.ZS').query('year>=2010').sort_values('year').groupby('code').last()
print('spend year dist', sp.year.value_counts().sort_index().to_dict())
g=wb('NY.GDP.PCAP.CD').query('year==2018').set_index('code').value
z=x.join(sp.value.rename('sp')).join(g.rename('gdp')).dropna(subset=['sp','gdp','lays']); z['spend_usd']=z.sp/100*z.gdp
m=smf.ols('lays ~ np.log(gdp) + np.log(spend_usd)',z).fit(cov_type='HC3')
print('n',len(z),m.params.round(3).to_dict(),'CI spend',m.conf_int().loc['np.log(spend_usd)'].round(3).tolist(),'R2',round(m.rsquared,3))
m3=smf.ols('lays ~ np.log(gdp) + np.log(sp)',z).fit(cov_type='HC3'); print('share spec',m3.params.round(3).to_dict(), m3.pvalues.round(3).to_dict())
mi=smf.ols('lays ~ np.log(gdp)',z).fit(); print('gdp only R2',round(mi.rsquared,3))
ms=smf.ols('lays ~ np.log(spend_usd)',z).fit(); print('spend-only R2',round(ms.rsquared,3))
print('corr log gdp, log spend_usd', np.corrcoef(np.log(z.gdp),np.log(z.spend_usd))[0,1].round(3))
# effect size: 1 SD log spend
print('SD log spend_usd',np.log(z.spend_usd).std().round(2),'-> LAYS',(m.params['np.log(spend_usd)']*np.log(z.spend_usd).std()).round(2))
X1=np.c_[np.log(z.gdp)]; X2=np.c_[np.log(z.gdp),np.log(z.spend_usd)]; y=z.lays.values
kf=KFold(10,shuffle=True,random_state=0)
for nm,X in [('gdp',X1),('gdp+spend',X2)]:
    s=cross_val_score(LinearRegression(),X,y,cv=kf,scoring='neg_root_mean_squared_error'); print(nm,'CV RMSE',(-s.mean()).round(3))
# with region/income
m4=smf.ols('lays ~ np.log(gdp) + np.log(spend_usd) + C(region)',z).fit(cov_type='HC3'); print('w region spend coef',m4.params['np.log(spend_usd)'].round(3),m4.pvalues['np.log(spend_usd)'].round(3))
print('missing spend among x:', len(x)-len(z), 'NGA in z', 'NGA' in z.index)
# gender
oo=o.query('year>=2015').sort_values('year').groupby('code').tail(1)
oo['gs']=oo.oos_f/oo.oos; print('n',len(oo),'girls>0.55',(oo.gs>0.55).sum(),'boys (<0.45)',(oo.gs<0.45).sum(), 'girls>0.5',(oo.gs>0.5).sum(),'boys>0.5',(oo.gs<0.5).sum())
print('child weighted visible: girls',round(oo.oos_f.sum()/1e6,1),'boys',round(oo.oos_m.sum()/1e6,1))
ssa=oo[oo.code.isin(meta[meta.region=='Sub-Saharan Africa'].index)]; print('SSA visible girls',round(ssa.oos_f.sum()/1e6,1),'boys',round(ssa.oos_m.sum()/1e6,1),'n',len(ssa),'girls-maj',(ssa.gs>0.5).sum())
big=oo.sort_values('oos',ascending=False).head(10)[['code','year','oos','gs']]; print(big.round(3))
boys51=oo[oo.gs<0.45]; print('boys-majority countries total OOS m',round(boys51.oos.sum()/1e6,2),'median size',boys51.oos.median())
girls17=oo[oo.gs>0.55]; print('girls-majority total m',round(girls17.oos.sum()/1e6,2), girls17.code.tolist())
