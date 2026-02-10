SELECT 
    client_id,
    COUNT(*) AS transaction_count
FROM transactions
WHERE 
    amount > 1000
    AND transaction_date >= DATE_SUB(CURDATE(), INTERVAL 3 MONTH)
GROUP BY client_id
HAVING COUNT(*) > 5
ORDER BY transaction_count DESC;
