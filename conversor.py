def celsius_para_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def converter_moeda(valor, cotacao, tipo='real_para_dolar'):
    if tipo == 'real_para_dolar':
        return valor / cotacao
    elif tipo == 'dolar_para_real':
        return valor * cotacao
    else:
        return "Tipo de conversão inválido. Use 'real_para_dolar' ou 'dolar_para_real'."