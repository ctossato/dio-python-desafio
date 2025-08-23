# Desafio: Criando um sistema bancário
# Criar um sistema bancário com as operações: sacar, depositar e visualizar extrato.
# operações: depósito, saque e extrato. apenas com 1 usuário
# Todos os depósitos devem ser armazenados em uma variável e exibidos na operação de extrato
# Deposito de valores positivos
# O sistema deve permitir realizar 3 saques diários com limite máximo de R$ 500,00 por saque
# Caso o usuário não tenha saldo em conta, o sistema deve exibir uma mensagem informando que não será possível sacar
# Todos os saques devem ser armazenados em uma variável e exibidos na operação de extrato.
# listar todos os depósitos e saques realizados na conta. No fim da listagem deve ser exibido o saldo atual da conta. 
# Se o extrato estiver em branco, exibir a mensagem: Não foram realizadas movimentações.
# Exibir no formato R$ xxx.xx

from datetime import datetime

def exibe_extrato(saldo):
    print("Exibindo seu extrato:\n")
    if extrato == "":
        print("Não foram realizadas movimentações")
    else:
        print(extrato)
    print(f"Saldo atual: R$ {saldo:.2f}")

menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
dia_ultimo_saque=""

while True:
    opcao = input(menu)

    if opcao == "d":
        valor_deposito=round(float(input("Deposito selecionado! Digite o valor de deposito (R$):")),2)
        if valor_deposito < 0.01: 
            print("Valor invalido")
            continue
        else:
            saldo += valor_deposito
            hora_atual = datetime.now()
            extrato += f"{hora_atual}: Deposito: R$ {valor_deposito:.2f} \n"

            print(f"Deposito realizado com sucesso no valor de R$ {valor_deposito:.2f}")
        
    elif opcao == "s":
        hoje = datetime.now().day

        if dia_ultimo_saque == hoje and numero_saques >= 3:
            print("Limite de saques excedido!")
            continue

        if dia_ultimo_saque != hoje:
            numero_saques = 0
        
        valor_saque=round(float(input("Saque selecionado! Digite o valor de saque (R$):")),2)

        if valor_saque < 0.01 or valor_saque > 500.00: 
            print("Valor invalido! O valor do saque deve ser positivo e menor que R$ 500,00")
            continue

        elif saldo >= valor_saque:
            saldo -= valor_saque
            dia_ultimo_saque = hoje
            numero_saques += 1
            hora_atual = datetime.now()
            extrato += f"{hora_atual}: Saque: R$ {valor_saque:.2f} \n"
            print(f"Saque realizado com sucesso no valor de R$ {valor_saque:.2f}")

        else:
            print("Valor invalido! Valor de saque excede o valor disponível.")

    elif opcao == "e":
        exibe_extrato(saldo)

    elif opcao == "q":
        exibe_extrato(saldo)
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
