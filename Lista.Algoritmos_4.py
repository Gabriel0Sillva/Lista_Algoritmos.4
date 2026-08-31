# ==========================
# 1. Máximo Divisor Comum (MDC)
# ==========================

def mdc(a, b):
    if b == 0:
        return a
    return mdc(b, a % b)

a = int(input("Digite o primeiro número: "))
b = int(input("Digite o segundo número: "))

print("MDC:", mdc(a, b))


# ==========================
# 2. Potência de um número
# ==========================

def potencia(x, n):
    if n == 0:
        return 1
    return x * potencia(x, n - 1)

x = int(input("Digite a base: "))
n = int(input("Digite o expoente: "))

print("Resultado:", potencia(x, n))


# ==========================
# 3. Inverter uma string
# ==========================

def inverter(texto):
    if len(texto) == 0:
        return ""
    return inverter(texto[1:]) + texto[0]

texto = input("Digite uma palavra: ")

print("Invertida:", inverter(texto))


# ==========================
# 4. Verificar palíndromo
# ==========================

def palindromo(texto):
    texto = texto.replace(" ", "").lower()

    if len(texto) <= 1:
        return True

    if texto[0] != texto[-1]:
        return False

    return palindromo(texto[1:-1])

texto = input("Digite uma palavra ou frase: ")

if palindromo(texto):
    print("É um palíndromo.")
else:
    print("Não é um palíndromo.")


# ==========================
# 5. Soma dos dígitos
# ==========================

def soma_digitos(numero):
    if numero == 0:
        return 0
    return numero % 10 + soma_digitos(numero // 10)

numero = int(input("Digite um número inteiro positivo: "))

print("Soma dos dígitos:", soma_digitos(numero))


# ==========================
# 6. Anagramas de uma string
# ==========================

def anagramas(texto):
    if len(texto) == 0:
        return [""]

    resultado = []

    for i in range(len(texto)):
        letra = texto[i]
        restante = texto[:i] + texto[i + 1:]

        for palavra in anagramas(restante):
            resultado.append(letra + palavra)

    return resultado

texto = input("Digite uma string: ")

for palavra in anagramas(texto):
    print(palavra)