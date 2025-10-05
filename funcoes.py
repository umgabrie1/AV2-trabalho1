def questao1():
    print("Executando Questão 1")
    
    frase = input("Digite uma frase: ")
    palavra = input("Digite uma palavra para buscar: ")

    frase_minuscula = frase.lower()
    palavra_minuscula = palavra.lower()
    palavras_frase = frase_minuscula.split()

    quantidade = 0
    for p in palavras_frase:
        if p == palavra_minuscula:
            quantidade += 1

    print("Quantidade encontrada:", quantidade)

def questao2():
    from conversor import celsius_para_fahrenheit, fahrenheit_para_celsius
    
    print("Executando Questão 2")

    print("Conversor de Temperatura")
    print("1. Celsius para Fahrenheit")
    print("2. Fahrenheit para Celsius")
    opcao = int(input("Escolha uma opção (1 ou 2): "))

    if opcao == 1:
        celsius = float(input("Digite a temperatura em Celsius: "))
        resultado = celsius_para_fahrenheit(celsius)
        print(f"{celsius}°C = {resultado:.2f}°F")
    elif opcao == 2:
        fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
        resultado = fahrenheit_para_celsius(fahrenheit)
        print(f"{fahrenheit}°F = {resultado:.2f}°C")
    else:
        print("Opção inválida.")

def questao3():
    print("Executando Questão 3")
    usuarios = {
        "admin": "1234",
        "joao": "senha123",
        "maria": "abc@2024"
    }

    usuario = input("Usuário: ")
    senha = input("Senha: ")

    if usuarios.get(usuario) == senha:
        print("Autenticação bem-sucedida!")
    else:
        print("Usuário ou senha incorretos.")

def questao4():
    print("Executando Questão 4")

    numero = int(input("Digite um número: "))
    if numero % 2 == 0:
        print("Par")
    else:
        print("Ímpar")

def questao5():
    print("Executando Questão 5")
    import notas
    notas_aluno = []

    while True:
        entrada = input("Digite uma nota (ou 'sair' para encerrar): ")

        if entrada.lower() == "sair":
            break

        try:
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas_aluno.append(nota)
            else:
                print("Digite uma nota entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número ou 'sair'.")

    if notas_aluno:
        print("\n--- Resultados ---")
        print(f"Média: {notas.media(notas_aluno):.2f}")
        print(f"Maior: {notas.maior(notas_aluno)}")
        print(f"Menor: {notas.menor(notas_aluno)}")
    else:
        print("Nenhuma nota foi informada.")
     
def questao6():
    print("Executando Questão 6")
    import conversor

    print("--- Conversor de Moedas ---")
    valor = float(input("Digite o valor a ser convertido: "))
    cotacao = float(input("Digite a cotação do dólar hoje: "))

    valor_em_dolar_padrao = conversor.converter_moeda(valor, cotacao)
    print(f"\n[Padrão] R$ {valor:.2f} equivalem a US$ {valor_em_dolar_padrao:.2f}")

    valor_em_real = conversor.converter_moeda(valor, cotacao, tipo='dolar_para_real')
    print(f"[Dólar->Real] US$ {valor:.2f} equivalem a R$ {valor_em_real:.2f}")