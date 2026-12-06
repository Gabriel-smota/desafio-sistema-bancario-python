import textwrap


def menu():
    menu = """\n
    ================ MENU ================
    [1]\t Depositar
    [2]\t Sacar
    [3]\t Extrato
    [4]\t Criar usuário
    [5]\t Criar conta
    [6]\t Listar contas
    [0] Sair
    =>"""
    return input(textwrap.dedent(menu))


def deposito(saldo, valor, extrato, /):

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("\033[32mDepósito realizado com sucesso!\033[0m")

    else:
        print("\033[31mOperação falhou! O valor informado é inválido.\033[0m")

    return saldo, extrato


def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("\033[31mOperação falhou! Você não tem saldo suficiente.\033[0m")

    elif excedeu_limite:
        print("\033[31mOperação falhou! o valor do saque excede o limite.\033[0m")

    elif excedeu_saques:
        print("\033[31mOperação falhou! Número máximo de saques excedido.\033[0m")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("\033[32mSaque realizado com sucesso!\033[0m")

    else:
        print("\033[31mOperação falhou! O valor informado é inválido.\033[0m")

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("===========================================")


def criar_usuario(usuarios):
    nome = input("Informe o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    cpf = input("Informe o CPF (somente números): ")
    if not cpf.isdigit():
        print("\033[31mCPF inválido. Por favor, informe apenas números.\033[0m")
        return
    endereco = input(
        "Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): "
    )

    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            print("\033[33mUsuário com esse CPF já cadastrado.\033[0m")
            return

    usuarios.append(
        {
            "nome": nome,
            "data_nascimento": data_nascimento,
            "cpf": cpf,
            "endereco": endereco,
        }
    )
    print("\033[32mUsuário criado com sucesso!\033[0m")


def criar_conta(usuarios, contas):
    cpf = input("Informe o CPF do usuário: ")
    usuario_encontrado = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            usuario_encontrado = True
            agencia = "0001"
            numero_conta = len(contas) + 1
            contas.append(
                {"agencia": agencia, "numero_conta": numero_conta, "cpf": cpf}
            )
            print("\033[32mConta criada com sucesso!\033[0m")
            return
    if not usuario_encontrado:
        print(
            "\033[33mUsuário não encontrado. Por favor, crie um usuário antes de criar uma conta.\033[0m"
        )


def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['cpf']}
        """

        print("=" * 100)
        print(textwrap.dedent(linha))


def main():
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:

        opcao = menu()

        if opcao == "1":

            valor = float(input("Informe o valor do depósito:"))
            saldo, extrato = deposito(saldo, valor, extrato)

        elif opcao == "2":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato, numero_saques = saque(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )

        elif opcao == "3":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "4":
            criar_usuario(usuarios)

        elif opcao == "5":
            criar_conta(usuarios, contas)

        elif opcao == "6":
            listar_contas(contas)

        elif opcao == "0":
            print("\033[32mObrigado por utilizar nosso sistema bancário!\033[0m")
            break

        else:
            print(
                "\033[31mOperação invalida, por favor selecione novamente a operação desejada.\033[0m"
            )


main()
