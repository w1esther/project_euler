max = 219000
somatorio = 0
for n in range(1, max+1):
    num = n**2
    if num%2 != 0:
        somatorio+= num
print(somatorio)