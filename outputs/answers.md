# Answer table

## Q1: Delivered orders after cleaning

```
 delivered_orders
           316981
```

```sql
SELECT COUNT(*) delivered_orders FROM orders;
```

## Q2: Net GMV by city since launch

```
     city     net_gmv
Bengaluru 32123771.74
   Mumbai 29164027.49
 Gurugram 17017372.66
Hyderabad 16815852.52
```

```sql
SELECT city, ROUND(SUM(gmv-refund),2) net_gmv FROM orders WHERE since_launch GROUP BY city ORDER BY 2 DESC;
```

## Q3: Night share of orders since launch (%)

```
 night_share_pct
           16.89
```

```sql
SELECT ROUND(100.0*AVG(period='night'),2) night_share_pct FROM orders WHERE since_launch;
```

## Q4: AOV night vs day since launch

```
period    aov
   day 575.30
 night 475.08
```

```sql
SELECT period, ROUND(AVG(gmv),2) aov FROM orders WHERE since_launch GROUP BY period;
```

## Q5: On-time % night vs day since launch

```
period  on_time_pct
   day        66.58
 night        80.31
```

```sql
SELECT period, ROUND(100.0*AVG(delivered_minutes<=promised_minutes),2) on_time_pct FROM orders WHERE since_launch GROUP BY period;
```

## Q6: Contribution margin per order since launch

```
period  cm_per_order
   day         97.17
 night        -21.52
```

```sql
SELECT period, ROUND((SUM(net_revenue-rider_cost-packaging) - CASE period WHEN 'night' THEN (SELECT SUM(cost) FROM store_cost) ELSE 0 END)/COUNT(*),2) cm_per_order
FROM orders WHERE since_launch GROUP BY period;
```

## Q7: Night contribution margin per order by city (most negative first)

```
     city  night_cm_per_order
Hyderabad              -52.14
 Gurugram              -50.65
   Mumbai               -9.41
Bengaluru               -1.77
```

```sql
SELECT o.city, ROUND((SUM(net_revenue-rider_cost-packaging)-s.cost)/COUNT(*),2) night_cm_per_order
FROM orders o JOIN store_cost s USING(city) WHERE since_launch AND period='night' GROUP BY o.city ORDER BY 2;
```

## Q8: Night repeat rate (%)

```
 night_repeat_pct
            85.72
```

```sql
SELECT ROUND(100.0*AVG(n>=2),2) night_repeat_pct FROM (SELECT customer_id, COUNT(*) n FROM orders WHERE since_launch AND period='night' GROUP BY 1);
```

## Q9: Refund rate (% of GMV) night vs day since launch

```
period  refund_rate_pct
   day            1.810
 night            2.719
```

```sql
SELECT period, ROUND(100.0*SUM(refund)/SUM(gmv),3) refund_rate_pct FROM orders WHERE since_launch GROUP BY period;
```

## Q10: Duplicate rows removed

```
 duplicate_rows
           3702
```

```sql
SELECT (SELECT COUNT(*) FROM orders_raw)-(SELECT COUNT(*) FROM dedup) duplicate_rows;
```

## Q11: Raw rows stamped in UTC

```
 utc_rows
   102224
```

```sql
SELECT COUNT(*) utc_rows FROM orders_raw WHERE created_at LIKE '%Z';
```

## Q12: Night orders per assigned user since launch

```
 free_per_user  control_per_user  lift_pct
        0.7467            0.6501     14.85
```

```sql
WITH g AS (SELECT experiment_group grp, COUNT(*) users FROM assignment GROUP BY 1),
n AS (SELECT grp, COUNT(*) orders FROM orders WHERE since_launch AND period='night' GROUP BY 1),
t AS (SELECT g.grp, 1.0*n.orders/g.users r FROM g JOIN n USING(grp))
SELECT ROUND(f.r,4) free_per_user, ROUND(c.r,4) control_per_user, ROUND(100*(f.r/c.r-1),2) lift_pct
FROM t f, t c WHERE f.grp='free_delivery' AND c.grp='control';
```
