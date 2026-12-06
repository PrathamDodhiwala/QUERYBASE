SELECT region, COUNT(*) AS n, SUM(amount) AS total FROM orders WHERE amount >= ? GROUP BY region ORDER BY total DESC;
