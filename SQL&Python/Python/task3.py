import pandas as pd
from datetime import datetime, timedelta

# Исходные данные
transactions = pd.DataFrame({
    "transaction_id": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "client_id": [101, 101, 101, 102, 102, 102, 102, 103, 103, 103],
    "transaction_date": [datetime(2023, 9, 1), datetime(2023, 9, 15), datetime(2023, 10, 1),
                         datetime(2023, 8, 1), datetime(2023, 9, 1), datetime(2023, 9, 20),
                         datetime(2023, 10, 5), datetime(2023, 7, 1), datetime(2023, 8, 15),
                         datetime(2023, 9, 30)],
    "amount": [500, 1000, 300, 200, 1500, 700, 400, 100, 200, 300],
})

# 1. Фильтруем транзакции за последние 3 месяца
cutoff_date = datetime.now() - timedelta(days=90)
filtered = transactions[transactions["transaction_date"] >= cutoff_date]

# 2. Группируем по client_id и считаем
grouped = filtered.groupby("client_id").agg({
    "transaction_id": "count",
    "amount": "sum"
}).reset_index()

grouped.columns = ["client_id", "transaction_count", "total_amount"]

# 3. Возвращаем клиентов с количеством транзакций > 5
result = grouped[grouped["transaction_count"] > 5]

print(result)
