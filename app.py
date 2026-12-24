import streamlit as st, pandas as pd, numpy as np
st.set_page_config(page_title='Zippto Night Owl', layout='wide')

@st.cache_data
def load():
    o = pd.read_csv('data/orders_clean.csv.gz', parse_dates=['ist'])
    cost = pd.read_csv('data/store_cost.csv').set_index('city').cost
    night = (o.hour < 4) & (o.ist >= '2026-09-28')
    # store cost per night order = city night store cost / city night orders
    o['store_cost'] = np.where(night, o.city.map(cost / o[night].city.value_counts()), 0)
    o['cm'] = .22*(o.gmv-o.discount) + o.delivery_fee - o.rider_cost - o.packaging - o.store_cost
    o['week'] = (o.ist.dt.normalize() - pd.Timestamp('2026-08-03')).dt.days//7 + 1
    o['band'] = pd.cut(o.hour, [-1,3,5,11,16,21,23], labels=['00-04','04-06','06-12','12-17','17-22','22-24']).astype(str)
    o['on_time'] = (o.delivered_minutes <= o.promised_minutes)*100
    o['group'] = o.grp.fillna('unassigned')
    return o

o = load()
st.title('Zippto Night Owl')
st.caption('Cleaned delivered orders, IST. Weeks start 3 Aug 2026; night delivery launched in week 9.')
f = o
for col, label in [('city','City'), ('band','Hour band'), ('group','Experiment group')]:
    pick = st.sidebar.multiselect(label, sorted(o[col].unique()))
    if pick: f = f[f[col].isin(pick)]
lo, hi = st.sidebar.slider('Week', 1, int(o.week.max()), (9, int(o.week.max())))
f = f[f.week.between(lo, hi)]
if f.empty:
    st.warning('No orders match these filters.'); st.stop()

def metrics(df, by):
    g = df.groupby(by)
    per = df.groupby([by, 'customer_id']).size()
    return pd.DataFrame({'orders': g.size(), 'GMV': g.gmv.sum(), 'AOV': g.gmv.mean(), 'CM per order': g.cm.mean(),
        'repeat %': (per >= 2).groupby(level=0).mean()*100, 'on-time %': g.on_time.mean()}).round(2)

k = metrics(f.assign(all='all'), 'all').iloc[0]
for box, (name, val) in zip(st.columns(6), k.items()):
    box.metric(name, f'{val:,.0f}' if name in ('orders','GMV') else f'{val:,.2f}')

st.subheader('Weekly trend')
measure = st.selectbox('Measure', list(k.index))
w = f.assign(period=np.where(f.hour < 4, 'night', 'day'))
st.line_chart(pd.DataFrame({p: metrics(d, 'week')[measure] for p, d in w.groupby('period')}))

st.subheader('Drill down: city → store → orders')
city = st.selectbox('City', ['All'] + sorted(f.city.unique()))
if city == 'All':
    st.dataframe(metrics(f, 'city'), width='stretch')
else:
    c = f[f.city == city]
    st.dataframe(metrics(c, 'store_id'), width='stretch')
    store = st.selectbox('Store', sorted(c.store_id.unique()))
    st.dataframe(c[c.store_id == store][['order_id','ist','gmv','discount','delivery_fee','refund','delivered_minutes','cm']].head(500), width='stretch', hide_index=True)
st.caption('Store cost is spread at city level across all night orders since launch, so week-filtered margins use that average. Repeat % = customers with 2+ orders within the selection.')
