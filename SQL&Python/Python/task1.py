def calculate_total_amount(transactions):
    """
    Принимает список словарей с транзакциями и возвращает общую сумму.
    
    Args:
        transactions (list): Список словарей с ключами 'transaction_id', 'client_id', 'amount'
    
    Returns:
        int/float: Общая сумма всех транзакций
    """
    total = sum(transaction['amount'] for transaction in transactions)
    return total


if __name__ == "__main__":
    transactions = [
        {"transaction_id": 1, "client_id": 101, "amount": 500},
        {"transaction_id": 2, "client_id": 102, "amount": 1000},
        {"transaction_id": 3, "client_id": 101, "amount": 300},
    ]
    
    result = calculate_total_amount(transactions)
    print(f"Общая сумма всех транзакций: {result}")
