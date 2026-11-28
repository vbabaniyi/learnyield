"""Mission 3: quick feasibility sweep used to score candidate research questions (exploratory, not confirmatory)."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import pandas as pd, numpy as np
from scipy import stats
from learnyield.data import load_all, countries
from learnyield.external import load as wb
d=load_all(); meta=pd.read_csv('data/external/wb_countries.csv').set_index('code')
L=countries(d['lays']).pivot(index='code',columns='year',values='lays')
E=wb('HD.HCI.EYRS').pivot(index='code',columns='year',values='value')
x=pd.DataFrame({'lays':L[2020],'eys':E[2020]}).dropna(); x['lost']=x.eys-x.lays; x['waste']=x.lost/x.eys
x=x.join(meta[['income','region']])
print('n',len(x)); print(x.groupby('income')[['eys','lays','lost','waste']].median().round(2))
print('corr eys-lays',x[['eys','lays']].corr().iloc[0,1].round(3),' corr eys-waste',x[['eys','waste']].corr().iloc[0,1].round(3))
# contradiction: high EYS low LAYS
x['res']=x.lays-np.poly1d(np.polyfit(x.eys,x.lays,1))(x.eys)
print('underperf (most negative LAYS resid):',x.nsmallest(8,'res')[['eys','lays','res']].round(2).to_dict('index'))
print('overperf:',x.nlargest(6,'res')[['eys','lays','res']].round(2).to_dict('index'))
# spending vs LAYS conditional on GDP
sp=wb('SE.XPD.PRIM.PC.ZS').query('year>=2010').sort_values('year').groupby('code').value.last()
g=wb('NY.GDP.PCAP.CD').query('year==2018').set_index('code').value
z=x.join(sp.rename('sp')).join(g.rename('gdp')).dropna(); z['spend_usd']=z.sp/100*z.gdp
import statsmodels.formula.api as smf
m=smf.ols('lays ~ np.log(gdp) + np.log(spend_usd)',z).fit(cov_type='HC3'); print('n',len(z)); print(m.params.round(3).to_dict(), m.pvalues.round(4).to_dict(),'R2',round(m.rsquared,3))
m2=smf.ols('lays ~ np.log(gdp)',z).fit(); print('gdp-only R2',round(m2.rsquared,3))
# waste in dollars per student-year: spend_usd * waste
z['wasted_usd']=z.spend_usd*z.waste; print(z.groupby('income').wasted_usd.median().round(0).to_dict())
# gender
en=countries(d['enrol']).query('year>=2010')
for l in ['pri','sec','ter']:
    t=en.dropna(subset=[f'{l}_f',f'{l}_m']).sort_values('year').groupby('code').tail(1)
    t['gpi']=t[f'{l}_f']/t[f'{l}_m']
    print(l,'n',len(t),'girls lag(<0.97)',(t.gpi<0.97).sum(),'boys lag(>1.03)',(t.gpi>1.03).sum(),'median',t.gpi.median().round(3))
# do gender gaps flip across levels? countries where girls lag at secondary but women lead tertiary
t={}
for l in ['sec','ter']:
    q=en.dropna(subset=[f'{l}_f',f'{l}_m']).sort_values('year').groupby('code').tail(1).set_index('code'); t[l]=q[f'{l}_f']/q[f'{l}_m']
tt=pd.DataFrame(t).dropna(); print('sec girls lag & ter women lead',((tt.sec<0.97)&(tt.ter>1.03)).sum(),'of',len(tt))
# OOS girls share vs no
o=countries(d['oos']).dropna(subset=['oos_m']).query('year>=2015').sort_values('year').groupby('code').tail(1)
o['gs']=o.oos_f/(o.oos_f+o.oos_m); print('OOS girls majority(>0.55)',(o.gs>0.55).sum(),'boys majority(<0.45)',(o.gs<0.45).sum(),'n',len(o))
# OOS population growth: school-age pop growth 2010-2020
p=wb('SP.PRM.TOTL.IN').pivot(index='code',columns='year',values='value'); gr=(p[2020]/p[2010]-1)
print('school-age pri pop growth 2010-20 median', gr.median().round(3), 'top', gr.nlargest(6).round(2).to_dict())
print('NGA', x.loc['NGA'].to_dict() if 'NGA' in x.index else None)
