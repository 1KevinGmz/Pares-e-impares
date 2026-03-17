entrada = input ("ingrese numeros separados por comas: ")

numeros = []
error = False

for valor in entrada.split(","):
    valor = valor.strip()
    try:
        numeros.append(int(valor))
    except:
        print(f"Error: '{valor}' no es un número válido")
        error = True

if not error:
    pares = [n for n in numeros if n % 2 == 0]
    impares = [n for n in numeros if n % 2 != 0]

    print("Los numeros pares son: ", pares)
    print ("Los numeros impares son: ", impares)
