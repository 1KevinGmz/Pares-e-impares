entrada = input ("ingrese numeros separados por comas: ")
numeros = list(map(int, entrada.split(",")))


pares = [n for n in numeros if n % 2 == 0]
impares = [n for n in numeros if n % 2 != 0]

print("Los numeros pares son:", pares)
print ("Los numeros impares son", impares)

