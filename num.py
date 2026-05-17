number = [10,20,30,40, 50]
capitalized_number = [num ** 2 for num in number]
print(*capitalized_number, sep=",")