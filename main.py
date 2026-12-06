import sqlite3,json
from pathlib import Path
c=sqlite3.connect('analytics.db');c.executescript('DROP TABLE IF EXISTS orders; CREATE TABLE orders(id INTEGER PRIMARY KEY, region TEXT, amount INTEGER);')
c.executemany('INSERT INTO orders VALUES(?,?,?)',[(i,['North','South','West'][i%3],i*10) for i in range(300)]);c.commit()
q='SELECT region, COUNT(*) AS n, SUM(amount) AS total FROM orders WHERE amount >= ? GROUP BY region ORDER BY total DESC'
result=c.execute(q,(100,)).fetchall();assert sum(r[1] for r in result)==290
Path('queries.sql').write_text(q+';\n');Path('query_results.json').write_text(json.dumps(result,indent=2));print(json.dumps(dict(records=300,matched=290,groups=result)))
