rates = {"USD": 84.0, "EUR": 91.5, "AED": 22.8}
bills = [("USD", 10), ("EUR", 5), ("JPY", 1000), ("AED", 20)]
total_amount = 0
for currency, amount in bills:
    if currency in rates:
        total_amount += rates[currency] * amount
print("Total Expense in INR:", total_amount)
