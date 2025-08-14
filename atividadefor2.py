numeros = [1, 2, 3, 4, 5]
soma = 0
for num in numeros:
    soma += num
    print("Soma (for):", soma)

soma = 0
i = 0
while i < len(numeros):
    soma += numeros[i]
    i += 1
print("Soma (while):", soma)