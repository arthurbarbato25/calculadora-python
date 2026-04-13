
def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        return "Erro: divisão por zero."
    return a / b


def mostrar_menu():
    print("\n=== CALCULADORA ===")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("5 - Sair")


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "5":
        print("Encerrando a calculadora...")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida. Tente novamente.")
        continue

    try:
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Erro: você precisa digitar números válidos.")
        continue

    if opcao == "1":
        resultado = somar(numero1, numero2)
        print(f"Resultado: {resultado}")

    elif opcao == "2":
        resultado = subtrair(numero1, numero2)
        print(f"Resultado: {resultado}")

    elif opcao == "3":
        resultado = multiplicar(numero1, numero2)
        print(f"Resultado: {resultado}")

    elif opcao == "4":
        resultado = dividir(numero1, numero2)
        print(f"Resultado: {resultado}")