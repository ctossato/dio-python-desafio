# Desafio 2
#Requisitos:
#  Separar em funções saque (argumentos keyword only), deposito, extrato
#  saque: (keyword only). 
#   Sugestão de argumentos: saldo, valor, extrato,limite, numero saques, limite_saques. 
#   Sugestão de retorno:saldo e extrato.
#  deposito: (positional only). 
#   Sugestão de argumentos: saldo, valor, extrato.
#   Sugestão de retorno: saldo e extrato.
#  extrato: nome (positional only e keyword only). 
#   Argumentos posicionais: saldo, 
#   argumentos nomeados: extrato.
#  Criar funções Cadastrar usuário (em lista) e Cadastrar conta
#    usuário: nome, dataNascimento, cpf, endereço 
#    (string endereço no formato: logradouro, nro - bairro - cidade/sigla Estado)
#    cpf: somente numeros, unico no cadastro
#    contas é uma lista com Agencia, numero da conta (sequencial) e usuário.
#    Agencia é fixo em "0001". Usuario pode ter mais de uma conta mas a conta somente um usuario. 

from datetime import datetime

def cadastrar_usuario(usuarios):
    """cadastra usuario

    Args:
        usuarios (list): Lista de usuarios

    Returns:
        None or list: Retorna usuarios atualizado ou None
    """

    print("Cadastro de Usuarios:\n")
    nome = input(" Digite o nome do usuario: ")
    data_nascimento = input(" Digite a data de nascimento: ")
    cpf = int(input(" Digite o CPF (apenas números): "))
    

    usuario_ja_cadastrado = False

    for usuario in usuarios:
        if cpf == usuario["cpf"]:
            usuario_ja_cadastrado = True
            break
    
    if usuario_ja_cadastrado:
        print("\nUsuario já cadastrado\n")
        return None
    
    endereco = input(" Digite o endereço: ")

    usuario = {"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco}
    print("\nCadastro realizado com Sucesso\n")
    return usuario

def obtem_usuario_por_cpf(usuarios, cpf):

    for indice, usuario in enumerate(usuarios):
        if cpf == usuario["cpf"]:
            return indice, usuario
        
    return None, None

def obtem_conta_por_nr(contas, numero_conta):

    for indice, conta in enumerate(contas):
        if numero_conta == conta["numero_conta"]:
            return indice, conta
        
    return None, None

def cadastrar_conta(usuarios, contas, ultima_conta_criada):
    """Cadastra conta

    Args:
        usuarios (list): usuarios
        contas (list): contas
        ultima_conta_criada (int): ultima_conta_criada

    Returns:
        integer: numero da conta
    """

    print("Cadastro de contas:\n")

    cpf = int(input(" Digite o CPF do usuario (apenas números): "))

    usuario_cadastrado = False

    for usuario in usuarios:
        if cpf == usuario["cpf"]:
            usuario_cadastrado = True
            break

    numero_conta = ultima_conta_criada + 1
    
    if usuario_cadastrado:
        nome_do_usuario = usuario["nome"]
        contas.append({"agencia": "001", "numero_conta": numero_conta, "cpf": cpf, "saldo":0, "extrato":"", "limite": 500, "numero_saques": 0, "limite_saques": 3})
        print("\nCadastro realizado com Sucesso!")
        print(f" Usuário: {nome_do_usuario}")
        print(f" Numero da conta nova: {numero_conta}\n")
        return numero_conta
    else:

        print("\nUsuario não encontrado!\n")
        return None
    

def exibe_extrato(saldo, *, extrato):
    print("Exibindo seu extrato:\n")
    if extrato == "":
        print(" Não foram realizadas movimentações")
    else:
        print(extrato)
    print(f" Saldo atual: R$ {saldo:.2f}")


def deposito(saldo, valor, extrato):
    
    if valor > 0:
        saldo += valor
        extrato += f" Depósito: R$ {valor:.2f}\n"

    else:
        print("\nOperação falhou! O valor informado é inválido.\n")
        return None, None
    
    return saldo, extrato

def saque(*,saldo, valor, extrato, limite, numero_saques, limite_saques):
    
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("\nOperação falhou! Você não tem saldo suficiente.\n")
        return None, None

    elif excedeu_limite:
        print("\nOperação falhou! O valor do saque excede o limite.\n")
        return None, None

    elif excedeu_saques:
        print("\nOperação falhou! Número máximo de saques excedido.\n")
        return None, None

    elif valor > 0:
        saldo -= valor
        extrato += f" Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("\nOperação falhou! O valor informado é inválido.\n")

    return saldo, extrato

menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[u] Cadastrar usuario
[c] Cadastrar conta
[q] Sair

=> """

usuarios = []
contas = []
ultima_conta_criada = 0

while True:

    opcao = input(menu)

    if opcao == "d":
        numero_conta = int(input("Digite o número da conta que deseja depositar: "))
        if numero_conta < 0:
            print("\nnumero_conta invalido!\n")
            continue
        
        indice_conta, conta = obtem_conta_por_nr(contas, numero_conta)
        if conta is None:
            print("\nConta não cadastrada!\n")
            continue
        
        valor = int(input("Digite o valor que deseja depositar: "))
        if valor < 0:
            print("\nvalor invalido!\n")
            continue

        saldo = conta["saldo"]
        extrato = conta["extrato"]

        novo_saldo, novo_extrato = deposito(saldo, valor, extrato)
        if novo_saldo is None:
            continue

        conta["saldo"] = novo_saldo
        conta["extrato"] = novo_extrato
        contas[indice_conta] = conta
        print(f"\nDepósito realizado com Sucesso!!\n Saldo: R${novo_saldo:.2f}\n")



    elif opcao == "s":
        numero_conta = int(input("Digite o número da conta que deseja sacar: "))
        if numero_conta < 0:
            print("\nnumero_conta invalido!\n")
            continue

        indice, conta = obtem_conta_por_nr(contas, numero_conta)
        if conta is None:
            print("\nConta não cadastrada!\n")
            continue
        
        saldo = conta["saldo"]
        extrato = conta["extrato"]
        limite = conta["limite"]
        numero_saques = conta["numero_saques"]
        limite_saques = conta["limite_saques"]

        valor = float(input("Digite o valor que deseja sacar: "))

        novo_saldo, novo_extrato = saque(valor=valor, saldo=saldo, extrato=extrato, limite=limite, numero_saques=numero_saques, limite_saques=limite_saques)

        if novo_saldo is None:
            continue

        conta["saldo"] = novo_saldo
        conta["extrato"] = novo_extrato
        conta["numero_saques"] += 1
        contas[indice] = conta
        print(f"\nSaque realizado com Sucesso!!\n Saldo: R${novo_saldo:.2f}\n")


    elif opcao == "u":
        cadastro = cadastrar_usuario(usuarios)
        if cadastro != None:
            usuarios.append(cadastro)

    elif opcao == "c":
        conta = cadastrar_conta(usuarios, contas, ultima_conta_criada)
        if conta != None:
            ultima_conta_criada = conta

    elif opcao == "e":
        numero_conta = int(input("Digite o número da conta que deseja obter o extrato: "))
        if numero_conta < 0:
            print("\nnumero_conta invalido!\n")
            continue

        indice, conta = obtem_conta_por_nr(contas, numero_conta)
        if conta is None:
            print("\nConta não cadastrada!\n")
            continue
        
        saldo = conta["saldo"]
        extrato = conta["extrato"]
        exibe_extrato(saldo, extrato=extrato)
        

    elif opcao == "q":
        break

    else:
        print("\nOperação inválida, por favor selecione novamente a operação desejada.\n")