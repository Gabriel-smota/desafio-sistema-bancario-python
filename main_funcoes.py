menu = """
[1]  Depositar
[2]  Sacar
[3] Extrato
[4] Criar usuário
[5] Criar conta
[0] Sair

=>"""

saldo = 0
limite = 500
extrato = ""
numero_de_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []

def deposito(saldo, valor, extrato, /):

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"

    else:
        print("Operação falhou! O valor informado é invalido.")

    return saldo, extrato


def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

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
        print("CPF inválido. Por favor, informe apenas números.")
        return
    endereco = input(
        "Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): "
    )

    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            print("Usuário com esse CPF já cadastrado.")
            return

    usuarios.append(
        {
            "nome": nome,
            "data_nascimento": data_nascimento,
            "cpf": cpf,
            "endereco": endereco,
        }
    )
    print("Usuário criado com sucesso!")


def criar_conta(usuarios, contas):
    cpf = input("Informe o CPF do usuário: ")
    usuario_encontrado = False
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            usuario_encontrado = True
            agencia = "0001"
            numero_conta = len(contas) + 1 
            contas.append({"agencia": agencia, "numero_conta": numero_conta, "cpf": cpf})
            print("Conta criada com sucesso!")
            return
    if not usuario_encontrado:
        print("Usuário não encontrado. Por favor, crie um usuário antes de criar uma conta.")

while True:

    opcao = input(menu)

    if opcao == "1":

        valor = float(input("Informe o valor do depósito:"))
        saldo, extrato = deposito(saldo, valor, extrato)

    elif opcao == "2":
        valor = float(input("Informe o valor do saque: "))

        saldo, extrato, numero_de_saques = saque(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_de_saques,
            limite_saques=LIMITE_SAQUES,
        )

    elif opcao == "3":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "4":
        criar_usuario(usuarios)

    
    elif opcao == "5":
        criar_conta(usuarios,contas)
   
   
   
    elif opcao == "0":
        print("Obrigado por utilizar nosso sistema bancário!")
        break

    else:
        print("Operação invalida, por favor selecione novamente a operação desejada.")
