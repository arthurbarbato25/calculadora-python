import os


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def pausar():
    input("\nPressione Enter para voltar ao menu...")


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        return None
    return a / b


def potencia(a, b):
    return a ** b


def porcentagem(percentual, valor):
    return (percentual / 100) * valor


def mostrar_menu():
    print(" CALCULADORA ")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Potência")
    print("6 - Porcentagem")
    print("7 - Ver histórico")
    print("8 - Limpar histórico")
    print("9 - Sair")


def ler_numero(mensagem):
    while True:
        try:
            entrada = input(mensagem)
            numero = float(entrada)
            return numero
        except ValueError:
            print("Erro: digite um número válido.")


def mostrar_historico(historico):
    print("\n=== HISTÓRICO ===")

    if not historico:
        print("Histórico vazio.")
        return

    for i, item in enumerate(historico, start=1):
        print(f"{i}. {item}")


def main():
    historico = []

    while True:
        limpar_tela()
        mostrar_menu()
        opcao = input("\nEscolha uma opção: ")

        if opcao == "9":
            limpar_tela()
            print("Encerrando a calculadora...")
            break

        elif opcao == "7":
            limpar_tela()
            mostrar_historico(historico)
            pausar()
            continue

        elif opcao == "8":
            historico.clear()
            print("\nHistórico apagado com sucesso.")
            pausar()
            continue

        elif opcao not in ["1", "2", "3", "4", "5", "6"]:
            print("\nOpção inválida. Tente novamente.")
            pausar()
            continue

        if opcao == "6":
            limpar_tela()
            print("=== PORCENTAGEM ===")
            percentual = ler_numero("Digite a porcentagem: ")
            valor = ler_numero("Digite o valor total: ")

            resultado = porcentagem(percentual, valor)
            operacao = f"{percentual}% de {valor} = {resultado}"

            print(f"\nResultado: {resultado}")
            historico.append(operacao)
            pausar()
            continue

        limpar_tela()
        print("=== OPERAÇÃO ===")
        numero1 = ler_numero("Digite o primeiro número: ")
        numero2 = ler_numero("Digite o segundo número: ")

        if opcao == "1":
            resultado = somar(numero1, numero2)
            operacao = f"{numero1} + {numero2} = {resultado}"

        elif opcao == "2":
            resultado = subtrair(numero1, numero2)
            operacao = f"{numero1} - {numero2} = {resultado}"

        elif opcao == "3":
            resultado = multiplicar(numero1, numero2)
            operacao = f"{numero1} * {numero2} = {resultado}"

        elif opcao == "4":
            resultado = dividir(numero1, numero2)
            if resultado is None:
                print("\nErro: divisão por zero.")
                pausar()
                continue
            operacao = f"{numero1} / {numero2} = {resultado}"

        elif opcao == "5":
            resultado = potencia(numero1, numero2)
            operacao = f"{numero1} ** {numero2} = {resultado}"

        print(f"\nResultado: {resultado}")
        historico.append(operacao)
        pausar()


if __name__ == "__main__":
    main()