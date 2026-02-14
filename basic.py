expenses = [
    {"title": "Food", "amount": 200},
    {"title": "Travel", "amount": 500},
    {"title": "Shopping", "amount": 300}
]

amounts = [expense["amount"] for expense in expenses]

total = sum(amounts)
highest = max(amounts)
av = total/len(amounts)

print(total)
print(highest)
print(av)