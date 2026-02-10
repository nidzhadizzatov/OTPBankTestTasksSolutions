import pandas as pd

# Исходные данные
accounts = pd.DataFrame({
    "client_id": [101, 102, 103],
    "balance": [5000, 10000, 7500],
})

loans = pd.DataFrame({
    "client_id": [101, 103],
    "loan_amount": [2000, 5000],
})

# Объединяем DataFrame по client_id с левым join
result = accounts.merge(loans, on="client_id", how="left")

# Заполняем пропущенные значения нулями
result["loan_amount"] = result["loan_amount"].fillna(0)

# Вычисляем net_balance
result["net_balance"] = result["balance"] - result["loan_amount"]

# Преобразуем в int для clean вывода
result["loan_amount"] = result["loan_amount"].astype(int)
result["net_balance"] = result["net_balance"].astype(int)

print(result)
