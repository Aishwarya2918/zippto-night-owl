"""Builds the SQLite DB, answers the 12 questions, exports the dashboard data."""
import sqlite3, re, pandas as pd
db = sqlite3.connect(':memory:')
for table, f in [('orders_raw','orders'),('assignment','experiment_assignment'),('stores','stores'),('rider_cost','cost_rider_by_hour'),('customers','customers')]:
    pd.read_csv(f'data/raw/{f}.csv').to_sql(table, db, index=False)
db.executescript(open('sql/01_clean.sql').read())

md = '# Answer table\n'
for block in re.split(r'(?m)^-- (?=Q\d)', open('sql/02_questions.sql').read())[1:]:
    title, query = block.split('\n', 1)
    res = pd.read_sql(query, db)
    md += f'\n## {title}\n\n```\n{res.to_string(index=False)}\n```\n\n```sql\n{query.strip()}\n```\n'
    print(title, '\n', res.to_string(index=False))
open('outputs/answers.md','w').write(md)

pd.read_sql('SELECT * FROM orders', db).drop(columns=['period','since_launch','net_revenue']).to_csv('data/orders_clean.csv.gz', index=False)
pd.read_sql('SELECT * FROM store_cost', db).to_csv('data/store_cost.csv', index=False)
