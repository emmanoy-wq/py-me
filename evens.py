#evens = [x for x in range(10) if x % 2 == 0]
#print (evens)

evens = []
for x in range (10):
    if x % 2 == 0:
        evens.append(x)
print (evens)