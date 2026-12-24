"""Unit economics, experiment readout and 4-week night forecast. Run after run.py."""
import pandas as pd, numpy as np
from scipy import stats
o=pd.read_csv('data/orders_clean.csv.gz',parse_dates=['ist'])
cost=pd.read_csv('data/store_cost.csv').set_index('city').cost
a=pd.read_csv('data/raw/experiment_assignment.csv'); c=pd.read_csv('data/raw/customers.csv')
o['net_rev']=.22*(o.gmv-o.discount)+o.delivery_fee
o['var_cm']=o.net_rev-o.rider_cost-o.packaging
o['night']=o.hour<4
post=o[o.ist>='2026-09-28'].copy(); pre=o[o.ist<'2026-09-28']
post['band']=pd.cut(post.hour,[-1,3,5,11,16,21,23],labels=['00-04','04-06','06-12','12-17','17-22','22-24'])
def econ(df,keys):
    g=df.groupby(keys,observed=True)
    t=g[['gmv','discount','delivery_fee','net_rev','rider_cost','packaging','var_cm','refund']].mean()
    t.insert(0,'orders',g.size()); return t
post['store']=np.where(post.night, post.city.map(cost/post[post.night].city.value_counts()),0)
post['cm']=post.var_cm-post.store
def table(keys):
    t=econ(post,keys); g=post.groupby(keys,observed=True)[['store','cm']].mean(); return t.join(g).round(2)
night=post[post.night]
n_cm=night.cm.mean(); n_ref=(night.var_cm-.22*night.refund).sum()-cost.sum()
out=['# Unit economics since launch (Rs per order)','## By period',table(['night']).to_string(),'## By hour band',table(['band']).to_string(),
 '## By city and period',table(['city','night']).to_string(),'## Night by experiment group',table(['night','grp']).to_string(),
 f'## Night totals\nStore cost Rs {cost.sum():,.0f}; night contribution Rs {night.cm.sum():,.0f}; after also deducting 22% of refunds Rs {n_ref:,.0f} ({n_ref/len(night):.2f}/order)',
 f'Break-even extra contribution needed per night order: Rs {-n_cm:.2f}']
w=post.groupby([((post.ist-pd.Timestamp('2026-09-28')).dt.days//7+1),'night']).cm.mean().unstack().round(2)
out+=['## CM per order by week since launch',w.to_string()]
open('outputs/unit_economics.md','w').write('\n\n'.join(out))

# ---------- experiment (intention to treat, all assigned users) ----------
u=a[['customer_id','experiment_group']].merge(c,how='left').set_index('customer_id')
def agg(df,p):
    g=df.groupby('customer_id')
    return pd.DataFrame({p+'n':g.size(),p+'gmv':g.gmv.sum(),p+'cm':g.var_cm.sum()})
u=u.join([agg(pre,'pre_'),agg(night,'night_'),agg(post[~post.night],'day_'),agg(post,'all_')]).fillna(0)
u['converted']=(u.night_n>0).astype(float)
u['tenure']=(pd.Timestamp('2026-09-28')-pd.to_datetime(u.signup_date)).dt.days
T=u.experiment_group=='free_delivery'; C=~T
srm=stats.chisquare([T.sum(),C.sum()]).pvalue
bal=[]
for name,x in [('pre orders',u.pre_n),('pre GMV',u.pre_gmv),('tenure days',u.tenure)]+[(f'city {k}',(u.city_==k if 'city_' in u else u.city==k).astype(float)) for k in cost.index]:
    smd=(x[T].mean()-x[C].mean())/np.sqrt((x[T].var()+x[C].var())/2)
    bal.append([name,x[T].mean(),x[C].mean(),smd,stats.ttest_ind(x[T],x[C],equal_var=False).pvalue])
bal=pd.DataFrame(bal,columns=['covariate','free','control','std_diff','p'])
def row(name,t,c_,se):
    d=t-c_; return [name,c_,t,d,d-1.96*se,d+1.96*se,100*d/c_,2*stats.norm.sf(abs(d/se))]
def mean(name,x):
    a_,b=x[T],x[C]; return row(name,a_.mean(),b.mean(),np.sqrt(a_.var()/len(a_)+b.var()/len(b)))
def ratio(name,num,den):
    r=[];v=[]
    for m in (T,C):
        y,x=u[num][m],u[den][m]; k=y.sum()/x.sum(); r.append(k); v.append((y-k*x).var()/len(y)/x.mean()**2)
    return row(name,r[0],r[1],np.sqrt(sum(v)))
res=pd.DataFrame([mean('night conversion (share of users)',u.converted),mean('night orders per user',u.night_n),
 ratio('night AOV','night_gmv','night_n'),ratio('night variable CM per order','night_cm','night_n'),
 mean('night variable CM per user',u.night_cm),mean('day orders per user',u.day_n),mean('all orders per user',u.all_n),
 mean('total variable CM per user',u.all_cm)],columns=['metric','control','free','diff','ci_low','ci_high','lift_pct','p'])
wk=[]
for i in range(8):
    s=pd.Timestamp('2026-09-28')+pd.Timedelta(weeks=i)
    k=night[(night.ist>=s)&(night.ist<s+pd.Timedelta(weeks=1))].groupby('customer_id').size().reindex(u.index,fill_value=0)
    r=mean(f'week {i+1}',k); wk.append(r)
wk=pd.DataFrame(wk,columns=res.columns)
res.to_csv('outputs/experiment_metrics.csv',index=False); wk.to_csv('outputs/experiment_weekly.csv',index=False)
open('outputs/experiment.md','w').write('\n\n'.join(['# Experiment readout',f'Users: free {T.sum()}, control {C.sum()}; sample ratio mismatch p={srm:.3f}',
 '## Balance before launch',bal.round(4).to_string(index=False),'## Effects (95% CI)',res.round(4).to_string(index=False),
 '## Novelty check: night orders per user by week',wk.round(4).to_string(index=False)]))

# ---------- forecast: recent level x weekday factor, backtested on last 2 weeks ----------
d=night.groupby(night.ist.dt.normalize()).size()
def fc(h,dates):
    f=h.groupby(h.index.dayofweek).mean()/h.mean(); lvl=h.tail(14).mean()
    return pd.Series([lvl*f[x.dayofweek] for x in dates],index=dates)
mape=(abs(fc(d[:-14],d.index[-14:])-d[-14:])/d[-14:]).mean()*100
f=fc(d,pd.date_range('2026-11-23',periods=28)).round()
f.rename('night_orders').rename_axis('date').to_csv('outputs/night_forecast_4w.csv')
open('outputs/forecast.md','w').write(f'Backtest MAPE on last 14 days: {mape:.1f}%. Forecast 4-week total: {f.sum():.0f}. Assumes no trend, holiday or price change.')
