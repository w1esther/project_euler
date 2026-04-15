max = 4000000
a, b = 1, 2
sum = 0

while a <= max:
    if a % 2 == 0:
        sum+=a
    a, b = b, b+a

print(sum)