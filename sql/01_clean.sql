-- IST conversion (legacy_pos rows end in Z = UTC) and city spellings
CREATE TABLE std AS
SELECT *, CASE WHEN created_at LIKE '%Z' THEN datetime(created_at,'+330 minutes') ELSE datetime(created_at) END AS ist,
 CASE lower(trim(city)) WHEN 'bengaluru' THEN 'Bengaluru' WHEN 'bangalore' THEN 'Bengaluru' WHEN 'blr' THEN 'Bengaluru'
  WHEN 'mumbai' THEN 'Mumbai' WHEN 'bombay' THEN 'Mumbai' WHEN 'gurugram' THEN 'Gurugram' WHEN 'gurgaon' THEN 'Gurugram'
  WHEN 'hyderabad' THEN 'Hyderabad' WHEN 'hyd' THEN 'Hyderabad' END AS city_clean
FROM orders_raw;
-- one row per (order_id, status)
CREATE TABLE dedup AS SELECT * FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY order_id,status ORDER BY source_system) rn FROM std) WHERE rn=1;
CREATE TABLE refunds AS SELECT replace(order_id,'-R','') order_id, SUM(-gmv) refund FROM dedup WHERE status='REFUNDED' AND lower(is_test) NOT IN ('true','1') GROUP BY 1;
-- refunds inherit the ORIGINAL order's time (they are stamped 6h later)
CREATE TABLE orders AS
SELECT d.order_id,d.customer_id,d.store_id,d.city_clean city,d.ist,d.gmv,d.discount,d.delivery_fee,d.promised_minutes,d.delivered_minutes,
 CAST(strftime('%H',d.ist) AS INT) hour,
 CASE WHEN CAST(strftime('%H',d.ist) AS INT)<4 THEN 'night' ELSE 'day' END period,
 d.ist>='2026-09-28' since_launch,
 COALESCE(r.refund,0) refund, a.experiment_group grp,
 0.22*(d.gmv-d.discount)+d.delivery_fee net_revenue, h.rider_cost_per_order rider_cost, 7.0 packaging
FROM dedup d
LEFT JOIN refunds r USING(order_id)
LEFT JOIN assignment a USING(customer_id)
JOIN rider_cost h ON h.hour=CAST(strftime('%H',d.ist) AS INT)
WHERE d.status='DELIVERED' AND lower(d.is_test) NOT IN ('true','1');
-- night store cost: every night-enabled store, every night since launch, with or without orders
CREATE TABLE store_cost AS
SELECT city, COUNT(*)*2300.0*(SELECT CAST(julianday(MAX(date(ist)))-julianday('2026-09-28') AS INT)+1 FROM orders WHERE period='day') cost
FROM stores WHERE lower(night_enabled) IN ('true','1') GROUP BY city;
