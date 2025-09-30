numero_decimal = int(input("Digite um número decimal: "))

if numero_decimal == 0:
    resultado_hexadecimal = "0"
else:
    resultado_hexadecimal = ""
    n = numero_decimal

    tabela_hexadecimal = {
        10: "A",
        11: "B",
        12: "C",
        13: "D",
        14: "E",
        15: "F"
    }

    while numero_decimal > 0:
        resto = numero_decimal % 16
        numero_decimal = numero_decimal // 16
        if resto < 10:
            digito = str(resto)
        else:
            digito = tabela_hexadecimal[resto]

        resultado_hexadecimal = digito + resultado_hexadecimal
print(f"O número decimal {numero_decimal} em hexadecimal é {resultado_hexadecimal}")