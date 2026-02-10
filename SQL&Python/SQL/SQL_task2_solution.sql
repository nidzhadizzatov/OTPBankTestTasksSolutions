-- SQL Задача 2
SELECT DISTINCT a.client_id
FROM accounts a
GROUP BY a.client_id
HAVING SUM(a.balance) < (
    SELECT COALESCE(SUM(l.loan_amount), 0)
    FROM loans l
    WHERE l.client_id = a.client_id
    AND l.end_date > CURDATE()
)
ORDER BY a.client_id;
