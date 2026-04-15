max = 600851475143
lista_primos = []
for n in range(1, max+1):
    for i in range(1, n):
        num_divisores = 0
        if n % i == 0:
            num_divisores+=1
        if num_divisores <= 2:
            lista_primos.append(n)

lista_divisores_primos = []
for elemento in lista_primos:
    if max%elemento == 0:
        lista_divisores_primos.append(elemento)

maior_divisor_primo = max(lista_divisores_primos)
print(maior_divisor_primo)
