"""Recomputes headline answers in pandas, independently of the SQL."""
import pandas as pd
o=pd.read_csv('data/raw/orders.csv'); z=o.created_at.str.endswith('Z')
t=pd.to_datetime(o.created_at.str.replace('T',' ').str.rstrip('Z')); o['ist']=t+pd.to_timedelta(z*330,unit='min')
d=o.drop_duplicates(['order_id','status']); d=d[~d.is_test]
x=d[d.status=='DELIVERED'].copy(); r=d[d.status=='REFUNDED']
x['refund']=x.order_id.map(dict(zip(r.order_id.str[:-2],-r.gmv))).fillna(0)
p=x[x.ist>='2026-09-28']; n=p.ist.dt.hour<4
cm=.22*(p.gmv-p.discount)+p.delivery_fee-p.ist.dt.hour.map(pd.read_csv('data/raw/cost_rider_by_hour.csv').set_index('hour').rider_cost_per_order)-7
print('Q1',len(x),'Q3',round(n.mean()*100,2),'Q4',p.gmv.groupby(n).mean().round(2).tolist())
print('Q6 [day,night]',round(cm[~n].mean(),2),round((cm[n].sum()-16*56*2300)/n.sum(),2))
print('Q8',round((p[n].customer_id.value_counts()>=2).mean()*100,2),'Q9',(p.refund.groupby(n).sum()/p.gmv.groupby(n).sum()*100).round(3).tolist())
