def soma(valor1, valor2):
    resultado = valor1 + valor2
    return resultado

def subtracao(valor1, valor2):
    resultado = valor1 - valor2
    return resultado

def divisao(valor1, valor2):
    if valor2 == 0:
        return "Erro: Divisão por zero"
    resultado = valor1 / valor2
    resto = valor1 % valor2
    return resultado, resto

def multiplicacao(valor1, valor2):
    resultado = valor1 * valor2
    return resultado

valor1 = float(input("Digite o primeiro valor: "))
sinal = input("Digite o sinal da operação (+, -, *, /): ")
valor2 = float(input("Digite o segundo valor: "))

if sinal == "+":
    resultado = soma(valor1, valor2)
    print(f"O resultado da soma é: {resultado}")

if sinal == "-":
    resultado = subtracao(valor1, valor2)
    print(f"O resultado da subtração é: {resultado}")

if sinal == "/":
    resultado, resto = divisao(valor1, valor2)
    if resultado == "Erro: Divisão por zero":
        print(resultado)
    else:
        print(f"O resultado da divisão é: {resultado} e o resto é: {resto}")

if sinal == "*":
    resultado = multiplicacao(valor1, valor2)
    print(f"O resultado da multiplicação é: {resultado}")