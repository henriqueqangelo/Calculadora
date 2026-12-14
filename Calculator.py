while True:

    num1 = float(input("Digite o primeiro numero: "))

    operador = input(
        "Escolha a operação (+, -, *, /, **): "
    )

    num2 = float(input("Digite o segundo numero: "))

    if operador == "+":
        resultado = num1 + num2

    elif operador == "-":
        resultado = num1 - num2

    elif operador == "*":
        resultado = num1 * num2

    elif operador == "/":
        if num2 != 0:
            resultado = num1 / num2
        else:
            print("Erro: Divisão por zero não é permitida.")
            continue

    elif operador == "**":
        resultado = num1 ** num2

    else:
        print("Operador inválido!")
        continue

    print(f"O resultado da operação {num1} {operador} {num2} é: {resultado}")

    opcao = input("Deseja continuar calculando? (s/n): ")

    if opcao.lower() == "n":
        print("Calculadora encerrada!")
        break

    elif opcao.lower() == "s":
        print("Continuando a calculadora...")

    else:
        print("Opção inválida! Encerrando calculadora...")
        break
