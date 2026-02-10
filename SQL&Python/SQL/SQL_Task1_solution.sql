-- SQL Задача 1: Сумма транзакций по клиентам за последний месяц

SELECT 
    client_id,
    SUM(amount) AS total_amount
FROM transactions
WHERE 
    amount > 0
    AND transaction_date >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
GROUP BY client_id
ORDER BY total_amount DESC;
