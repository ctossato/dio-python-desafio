# Desafio 3
#Requisitos:
# Atualizar a implementação do sistema bancario para armazenar os dados de clientes e
#  contas bancarias em objetos ao inves de dicionarios, conforme UML

from datetime import date, datetime
from abc import ABC, abstractmethod

class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self):
        pass

    @property
    @abstractmethod
    def data(self):
        pass

    @abstractmethod
    def registrar(self, conta: "Conta"):
        pass

class Cliente:
    def __init__(self, endereco: str):
        self._endereco = endereco
        self._contas = []

    def adicionar_conta(self, conta : "Conta"):
        self._contas.append(conta)

    def realizar_trasacao(self, conta: "Conta", trasacao: Transacao):
        trasacao.registrar(conta)

    

class PessoaFisica(Cliente):
    def __init__(self, cpf: str, nome: str, data_nascimento: date, endereco: str):
        self._cpf = cpf
        self._nome = nome
        self._data_nascimento = data_nascimento
        super().__init__(endereco)

    @property
    def nome(self):
        return self._nome

    @property
    def cpf(self):
        return self._cpf

class Historico():

    def __init__(self):
        self.transacoes : list[Transacao]= []

    def adicionar_transacao(self, transacao: Transacao):
        self.transacoes.append(transacao)

    def __str__(self):
        extrato = ""

        if not self.transacoes:
            print(" Não foram realizadas movimentações\n")
        else:
            for transacao in self.transacoes:
                extrato += f"Transação: {transacao.__class__.__name__} \t| Data da transação: {transacao.data.strftime('%d/%m/%Y %H:%M:%S')} \t| Valor: R$ {transacao.valor:.2f}\n"
        
        return extrato

class Conta():
    def __init__(self, numero: int, cliente : Cliente, agencia: str = "001", saldo: float = 0):
        self._numero = numero
        self._cliente = cliente
        self._agencia = agencia
        self._saldo = saldo
        self._historico = Historico()

    @property
    def saldo(self) -> float:
        return self._saldo
    
    @property
    def numero(self) -> int:
        return self._numero
    
    @property
    def cliente(self) -> Cliente:
        return self._cliente
    
    @property
    def historico(self) -> Historico:
        return self._historico
    
    def sacar(self, valor: float) -> bool:

        saldo = self.saldo
        excedeu_saldo = valor > saldo

        if excedeu_saldo:
            print("\nOperação falhou! Você não tem saldo suficiente.\n")
        elif valor > 0:
            self._saldo -= valor
            print("\nOperação de saque realizada com sucesso.\n")
            return True
        else:
            print("\nOperação falhou! O valor informado é inválido.\n")

        return False

    def depositar(self, valor: float) -> bool:
        if valor > 0:
            self._saldo += valor
            return True
        else:
            print("\nOperação falhou! O valor informado é inválido.\n")
            return False

    @classmethod
    def nova_conta(cls, cliente : Cliente, numero: int) -> "Conta":
        return cls(numero, cliente)

class ContaCorrente(Conta):
    def __init__(self, numero: int, cliente : Cliente, agencia: str = "001", saldo: float = 0, limite: float = 100, limite_saques: int = 3):
        self._limite = limite
        self._limite_saques = limite_saques
        super().__init__(numero, cliente, agencia, saldo)

    def sacar(self, valor: float) -> bool:
        
        excedeu_limite = valor > self._limite

        historico = self._historico.transacoes[-self._limite_saques:]
        hoje = datetime.now().day

        contador_saques_de_hoje = 0
        if historico:
            for transacao in historico:
                if transacao.data.day == hoje and type(transacao).__name__ == "Saque":
                    contador_saques_de_hoje += 1


        if excedeu_limite:
            print("\nOperação falhou! O valor do saque excede o limite.\n")

        elif contador_saques_de_hoje >= 3:
            print("\nOperação falhou! Número máximo de saques excedido.\n")
        else:
            return super().sacar(valor)        

        return False

class Deposito(Transacao):

    def __init__(self, valor: float ):
        self._valor = valor
        self._data = None

    @property
    def valor(self):
        return self._valor

    @property
    def data(self):
        return self._data

    def registrar(self, conta: Conta):
        self._data = datetime.now()
        if conta.depositar(self._valor):
            conta.historico.adicionar_transacao(self)
            return True

class Saque(Transacao):

    def __init__(self, valor: float):
        self._valor = valor
        self._data = None

    @property
    def valor(self):
        return self._valor

    @property
    def data(self):
        return self._data

    def registrar(self, conta: Conta):
        self._data = datetime.now()
        if conta.sacar(self._valor):
            conta.historico.adicionar_transacao(self)
            return True

def obtem_usuario_por_cpf(usuarios, cpf):

    for indice, usuario in enumerate(usuarios):
        if cpf == usuario.cpf:
            return indice, usuario
        
    return None, None

def obtem_conta_por_nr(contas, numero_conta) -> tuple[int, Conta]:
    """Obtem objeto conta pelo numero da conta

    Args:
        contas (list[Conta]): Lista de contas adastradas
        numero_conta (int): numero da conta desejada

    Returns:
        Tupla: tuple[int, Conta]:
            - int: indice na lista contas
            - Conta: objeto Conta encontrado
    """

    for indice, conta in enumerate(contas):
        if numero_conta == conta.numero:
            return indice, conta
        
    return None, None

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
    
    for usuario in usuarios:
        if cpf == usuario.cpf:
            print("\nUsuario já cadastrado\n")
            return None
            
    endereco = input(" Digite o endereço: ")

    usuario = PessoaFisica(cpf, nome, data_nascimento, endereco)
    #{"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco}
    print("\nCadastro realizado com Sucesso\n")
    return usuario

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
        if cpf == usuario.cpf:
            usuario_cadastrado = True
            break

    numero_conta = ultima_conta_criada + 1
    
    if usuario_cadastrado:
        nome_do_usuario = usuario.nome
        nova_conta = ContaCorrente(numero_conta,usuario)
        contas.append(nova_conta)
        print("\nCadastro realizado com Sucesso!")
        print(f" Usuário: {nome_do_usuario}")
        print(f" Numero da conta nova: {numero_conta}\n")
        return numero_conta
    else:

        print("\nUsuario não encontrado!\n")
        return None
    

def exibe_extrato(conta):
    saldo = conta.saldo
    extrato = conta.historico
    
    print("Exibindo seu extrato:\n")
    print(extrato)
    print(f" Saldo atual: R$ {saldo:.2f}")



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

        valor = float(input("Digite o valor que deseja depositar: "))

        resultado_deposito = Deposito(valor).registrar(conta)

        if resultado_deposito:
            print(f"\nDepósito realizado com Sucesso!!\n Saldo: R${conta.saldo:.2f}\n")
        else:
            print(f"\nDepósito falhou!! {resultado_deposito}\n")

    elif opcao == "s":
        numero_conta = int(input("Digite o número da conta que deseja sacar: "))
        if numero_conta < 0:
            print("\nnumero_conta invalido!\n")
            continue

        indice, conta = obtem_conta_por_nr(contas, numero_conta)
        if conta is None:
            print("\nConta não cadastrada!\n")
            continue

        valor = float(input("Digite o valor que deseja sacar: "))
        if valor < 0:
            print("\nvalor invalido!\n")
            continue
        
        resultado_saque = Saque(valor).registrar(conta)

        if resultado_saque:
            print(f"\nSaque realizado com Sucesso!!\n Saldo: R${conta.saldo:.2f}\n")
        else:
            print(f"\nSaque falhou!!\n")


    elif opcao == "u":
        cadastro = cadastrar_usuario(usuarios)
        if cadastro != None:
            usuarios.append(cadastro)

    elif opcao == "c":
        numero_conta = cadastrar_conta(usuarios, contas, ultima_conta_criada)
        if numero_conta != None:
            ultima_conta_criada = numero_conta

    elif opcao == "e":
        numero_conta = int(input("Digite o número da conta que deseja o extrato: "))
        if numero_conta < 0:
            print("\nnumero_conta invalido!\n")
            continue
        
        indice_conta, conta = obtem_conta_por_nr(contas, numero_conta)
        if conta is None:
            print("\nConta não cadastrada!\n")
            continue
        
        exibe_extrato(conta)

    elif opcao == "q":
        break

    else:
        print("\nOperação inválida, por favor selecione novamente a operação desejada.\n")