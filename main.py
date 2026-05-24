conta = 0

def divisoria():
    print('====================')


def menu():
    print('1 - Depositar')
    print('2 - Sacar')
    print('3 - Saldo')
    print('4 - Sair')


def depositar(conta):
    divisoria()

    valor = int(input('Digite o valor do depósito: '))

    if valor > 0:
        conta += valor
        print(f'Depósito de R${valor} realizado!')
    else:
        print('Valor inválido!')

    divisoria()
    return conta


def saldo(conta):
    divisoria()
    print(f'Saldo da conta: R${conta}')
    divisoria()


def sacar(conta):
    divisoria()

    saque = int(input('Digite o valor do saque: '))

    if saque <= 0:
        print('Valor inválido!')

    elif saque > conta:
        print('Saldo insuficiente!')

    else:
        conta -= saque
        print('Saque liberado!')

    divisoria()
    return conta


divisoria()
print(' - CAIXA ELETRÔNICO - ')
divisoria()

escolha = 0

while escolha != 4:

    menu()
    escolha = int(input('=> '))

    if escolha == 1:
        conta = depositar(conta)

    elif escolha == 2:
        conta = sacar(conta)

    elif escolha == 3:
        saldo(conta)

    elif escolha == 4:
        print('Você saiu do Caixa Eletrônico!')

    else:
        print('Por favor, escolha uma opção válida!')