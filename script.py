a = [3, 6, 2]

try:
    b = max(x for x in a if a) + 1
except:
    b=1
print(b)