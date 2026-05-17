# def winning_streak(win, lose):
# 	win = win + 1
# 	lose = lose - 1
# 	return (win, lose)
# print(winning_streak(16,4))

# def raise_both(num1, num2):
#     new1 = num1 ** num2
#     new2 = num2 ** num1
#     return (new1, new2)
# print(raise_both(2, 3))

# def raise_both(num1, num2):
#     return( num1 ** num2, num2 ** num1)
# print(raise_both(2, 3))

def winning_streak(results):
    longest = 0
    current = 0
    
    for win in results:
        if win == "W":
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    
    return longest

results = ["W", "W", "L", "L", "L", "W"]
print(winning_streak(results))
