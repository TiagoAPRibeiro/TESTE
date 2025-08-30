# Teste de python para o GITHUB 




def soma(a, b):
    resultado = a + b
    return resultado


def multi(a,b):
    resultado = a* b
    return resultado


i = 1
a = int(input(f"Digite o {i} numero:\n"))
b = int(input(f"Digite o {i+1} numero:\n"))
resultadosoma = soma(a, b)
print(f"A soma dos numeros {a} com {b} é = {resultadosoma}")
resultadomulti = multi(a, b)
print(f"A multiplicação dos numeros {a} com {b} é = {resultadomulti}")

         