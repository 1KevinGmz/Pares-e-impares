
#Lista fija de numeros

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]

pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]

print ("Números pares: ", pares)
print("Números impares: ", impares)

